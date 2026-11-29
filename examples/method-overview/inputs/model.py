import torch
import torch.nn as nn
import torch.nn.functional as F


class FusionBlock(nn.Module):
    def __init__(self, dim=768, heads=8):
        super().__init__()
        self.cross_attn = nn.MultiheadAttention(dim, heads, batch_first=True)
        self.gate = nn.Linear(2 * dim, dim)
        self.norm1 = nn.LayerNorm(dim)
        self.norm2 = nn.LayerNorm(dim)
        self.ffn = nn.Sequential(nn.Linear(dim, 4 * dim), nn.GELU(), nn.Linear(4 * dim, dim))

    def forward(self, img_tokens, txt_tokens):
        attn, _ = self.cross_attn(self.norm1(img_tokens), txt_tokens, txt_tokens)
        pooled = txt_tokens.mean(dim=1, keepdim=True).expand_as(img_tokens)
        g = torch.sigmoid(self.gate(torch.cat([img_tokens, pooled], dim=-1)))
        x = img_tokens + g * attn
        return x + self.ffn(self.norm2(x))


class TextGuidedSegmenter(nn.Module):
    def __init__(self, image_encoder, text_encoder, depth, heads, dim=768):
        super().__init__()
        self.image_encoder = image_encoder
        self.text_encoder = text_encoder
        for p in list(self.image_encoder.parameters()) + list(self.text_encoder.parameters()):
            p.requires_grad = False
        self.text_proj = nn.Linear(512, dim)
        self.fusion = nn.ModuleList([FusionBlock(dim, heads) for _ in range(depth)])
        self.decoder = nn.Sequential(
            nn.ConvTranspose2d(dim, 256, 2, stride=2), nn.GELU(),
            nn.ConvTranspose2d(256, 64, 2, stride=2), nn.GELU(),
            nn.Conv2d(64, 1, 1),
        )

    def forward(self, image, text):
        img = self.image_encoder(image)                # B x 1024 x 768 (32 x 32 grid)
        txt = self.text_proj(self.text_encoder(text))  # B x L x 768
        for block in self.fusion:
            img = block(img, txt)
        b, n, c = img.shape
        side = int(n ** 0.5)
        fmap = img.transpose(1, 2).reshape(b, c, side, side)
        logits = self.decoder(fmap)                    # B x 1 x H/4 x W/4
        return F.interpolate(logits, size=image.shape[-2:], mode="bilinear", align_corners=False)


def build_model(cfg, image_encoder, text_encoder):
    fusion = cfg["model"]["fusion"]
    return TextGuidedSegmenter(image_encoder, text_encoder, fusion["depth"], fusion["heads"])


def loss_fn(logits, target, lam):
    prob = torch.sigmoid(logits)
    dice = 1 - (2 * (prob * target).sum() + 1) / (prob.sum() + target.sum() + 1)
    bce = F.binary_cross_entropy_with_logits(logits, target)
    return dice + lam * bce


@torch.no_grad()
def predict(model, image, text, threshold):
    return (torch.sigmoid(model(image, text)) > threshold).float()
