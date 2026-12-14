#!/usr/bin/env python3
"""Lock the Character, Lock the Look - AI Video Formula"""

def generate_formula():
    formula = """1.Reference sheet: frontal+3/4+profile Zara (woman28, auburn bob, grey eyes, olive#8B7355, 5'6", navy peacoat, silver compass). Export 1024×1024. 2.LoRA: 20imgs, 1500steps, lr=1e-4, rank=16, trigger="zara_char", weight=0.8. 3.Seed=7429158 locked all. 4.Shot template: "[zara_char],[ACTION],[CAM:MCU/wide/OTS],[LIGHT:key45° fill0.3],[BG:cafe wood#5C4033/street cobble#6B7280],[STYLE:cinematic grain 35mm],seed. Negative:distorted face,extra limbs,hair color change,wardrobe swap,blur,artifacts. 5.Voice: 30s clean mono16kHz→profile ID, lock all. 6.Lip-sync: force-align dialogue±50ms, phoneme→viseme. 7.Transitions: crossfade12f or match-cut compass/hands. 8.Props check: compass silver, peacoat navy, per batch. 9.Upscale: RealESRGAN2× 1080p→RIFE 60fps sens0.5. 10.QA: drift?re-seed+img2img ref. Flicker?temporal denoise. Pop?20ms crossfade. 11.Export: H.264 CRF=18, 1920×1080, AAC192kbps. 12.Troubleshoot: face drift→LoRA0.9+ControlNet tile. Voice waver→re-clone60s. Jitter→optical flow interp."""
    return formula

if __name__ == "__main__":
    import os
    formula = generate_formula()
    
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(formula)
    
    print(formula)
    print(f"\nCharacter count: {len(formula)}")

