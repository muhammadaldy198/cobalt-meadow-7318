#!/usr/bin/env python3
"""Lock the Character, Lock the Look - AI Video Formula"""

def generate_formula():
    formula = """1.Reference Sheet: frontal+3/4+profile Zara(woman28,auburn bob,grey eyes,olive#8B7355,5'6",1:1.6:2 head:torso:legs,navy peacoat,silver compass).Export 1024². 2.LoRA: 20img,1500steps,lr=1e-4,rank16,trigger="zara_char",wt0.8. 3.Seed7429158 all. 4.Template:"[zara_char],[ACTION],[EXPR:neutral/smile/frown],[POSE:stand/sit],[CAM:MCU/wide/OTS],[LIGHT:key45° fill0.3],[BG:cafe#5C4033/street#6B7280],[STYLE:35mm grain],seed.Negative Prompt:face/limb/hair/wardrobe distort,blur,artifact. 5.Continuity:peacoat+compass+BG locked/batch. 6.Voice:30s mono16kHz→ID lock. 7.Dialogue:[beat0.8s][pause0.3s]timing.Lip-sync:±50ms phoneme→viseme. 8.Audio:ambience cafe18dB/street15dB per BG.Music:piano12dB peaks.SFX:compass-click/door-creak synced. 9.Transitions:xfade12f/match-cut compass. 10.Upscale:RealESRGAN2×→Frame Interpolation RIFE 60fps sens0.5. 11.Troubleshooting:drift?reseed+img2img.Swap?ControlNet+inpaint.Flicker?denoise.Artifact?img2img dn0.3.Persist?LoRA wt0.9. 12.Export:H.264 CRF18,1920×1080,AAC192k."""
    return formula

if __name__ == "__main__":
    import os
    formula = generate_formula()
    
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(formula)
    
    print(formula)
    print(f"\nCharacter count: {len(formula)}")

