# 3 Method

## 3.1 Overview

Given an image I ∈ R^{H×W×3} and a text prompt, our model predicts a binary mask M ∈ {0,1}^{H×W}. Images are resized to H = W = 512. A pretrained ViT-B/16 image encoder turns the image into a 32 × 32 grid of image tokens F with 768 channels. A pretrained CLIP text encoder turns the prompt into L text tokens with 512 channels, and a linear layer projects them to 768 channels. We call the projected text tokens T. Both encoders are frozen.

## 3.2 Cross-Modal Fusion Adapter (CMFA)

Our contribution is CMFA, a stack of 3 fusion blocks between the encoders and the mask decoder. Every block receives the same text tokens T. Each block applies LayerNorm (LN) to the image tokens before attention and before the feed-forward network, and computes:

1. cross-attention from the image tokens (queries) to the text tokens (keys and values);
2. a gated residual update,
   F' = F + g ⊙ CrossAttn(LN(F), T),  g = σ(W_g [F; T̄]),   (2)
   where T̄ is the mean of the text tokens, copied to every image token, and [· ; ·] is concatenation;
3. a feed-forward network with a residual connection, F'' = F' + FFN(LN(F')).

## 3.3 Mask Decoder

The fused tokens are reshaped to a 32 × 32 feature map. A light decoder upsamples it with two transposed convolutions to H/4 × W/4 and predicts mask logits, which are bilinearly upsampled to H × W.

## 3.4 Training and Inference

Only the text projection, CMFA and the mask decoder are trained. The loss is

   L = L_Dice + λ L_BCE,  λ = 0.5,   (3)

computed between the predicted logits and the ground-truth mask. At inference, the logits pass through a sigmoid and are thresholded at 0.5.
