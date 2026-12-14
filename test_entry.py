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
        "negative"
    ]
    
    for keyword in required_keywords:
        assert keyword.lower() in content.lower(), f"Required keyword '{keyword}' not found in output"
    
    # Check that content matches expected formula
    expected = """1.Reference sheet: frontal+3/4+profile Zara (woman28, auburn bob, grey eyes, olive#8B7355, 5'6", navy peacoat, silver compass). Export 1024×1024. 2.LoRA: 20imgs, 1500steps, lr=1e-4, rank=16, trigger="zara_char", weight=0.8. 3.Seed=7429158 locked all. 4.Shot template: "[zara_char],[ACTION],[CAM:MCU/wide/OTS],[LIGHT:key45° fill0.3],[BG:cafe wood#5C4033/street cobble#6B7280],[STYLE:cinematic grain 35mm],seed. Negative:distorted face,extra limbs,hair color change,wardrobe swap,blur,artifacts. 5.Voice: 30s clean mono16kHz→profile ID, lock all. 6.Lip-sync: force-align dialogue±50ms, phoneme→viseme. 7.Transitions: crossfade12f or match-cut compass/hands. 8.Props check: compass silver, peacoat navy, per batch. 9.Upscale: RealESRGAN2× 1080p→RIFE 60fps sens0.5. 10.QA: drift?re-seed+img2img ref. Flicker?temporal denoise. Pop?20ms crossfade. 11.Export: H.264 CRF=18, 1920×1080, AAC192kbps. 12.Troubleshoot: face drift→LoRA0.9+ControlNet tile. Voice waver→re-clone60s. Jitter→optical flow interp."""
    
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
