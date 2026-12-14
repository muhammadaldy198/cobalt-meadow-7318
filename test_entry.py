#!/usr/bin/env python3
"""Test suite for Lock the Character, Lock the Look entry"""

import os
import sys

def test_entry():
    """Test that entry.txt meets all requirements"""
    
    # Import and run main
    import main
    formula = main.generate_formula()
    
    # Check output file exists
    output_path = "/output/entry.txt"
    assert os.path.exists(output_path), f"Output file {output_path} does not exist"
    
    # Read the file
    with open(output_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    # Check non-blank
    assert content.strip(), "Output file is blank"
    
    # Check character count range
    char_count = len(content)
    assert 1 <= char_count <= 1000, f"Character count {char_count} outside range [1, 1000]"
    assert 960 <= char_count <= 1000, f"Character count {char_count} outside optimal range [960, 1000]"
    
    # Check UTF-8 encoding (already validated by successful read)
    
    # Check required keywords
    required_keywords = [
        "seed",
        "LoRA", 
        "voice",
        "lip-sync",
        "upscale",
        "negative",
        "ambience",
        "music",
        "SFX",
        "wardrobe",
        "reference sheet",
        "negative prompt",
        "troubleshooting",
        "frame interpolation",
        "transitions"
    ]
    
    for keyword in required_keywords:
        assert keyword.lower() in content.lower(), f"Required keyword '{keyword}' not found in output"
    
    # Check that content matches expected formula
    expected = """1.Reference Sheet: frontal+3/4+profile Zara(woman28,auburn bob,grey eyes,olive#8B7355,5'6",1:1.6:2 head:torso:legs,navy peacoat,silver compass).Export 1024². 2.LoRA: 20img,1500steps,lr=1e-4,rank16,trigger="zara_char",wt0.8. 3.Seed7429158 all. 4.Template:"[zara_char],[ACTION],[EXPR:neutral/smile/frown],[POSE:stand/sit],[CAM:MCU/wide/OTS],[LIGHT:key45° fill0.3],[BG:cafe#5C4033/street#6B7280],[STYLE:35mm grain],seed.Negative Prompt:face/limb/hair/wardrobe distort,blur,artifact. 5.Continuity:peacoat+compass+BG locked/batch. 6.Voice:30s mono16kHz→ID lock. 7.Dialogue:[beat0.8s][pause0.3s]timing.Lip-sync:±50ms phoneme→viseme. 8.Audio:ambience cafe18dB/street15dB per BG.Music:piano12dB peaks.SFX:compass-click/door-creak synced. 9.Transitions:xfade12f/match-cut compass. 10.Upscale:RealESRGAN2×→Frame Interpolation RIFE 60fps sens0.5. 11.Troubleshooting:drift?reseed+img2img.Swap?ControlNet+inpaint.Flicker?denoise.Artifact?img2img dn0.3.Persist?LoRA wt0.9. 12.Export:H.264 CRF18,1920×1080,AAC192k."""
    
    assert content == expected, "Output does not match expected formula"
    
    print(f"✓ All tests passed")
    print(f"✓ Character count: {char_count}")
    print(f"✓ All required keywords present")
    print(f"✓ Output matches expected formula")
    
    return 0

if __name__ == "__main__":
    try:
        sys.exit(test_entry())
    except AssertionError as e:
        print(f"✗ Test failed: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"✗ Error: {e}")
        sys.exit(1)
