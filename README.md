# Character Consistency AI Video Formula

[![make.fun](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/muhammadaldy198/cobalt-meadow-7318/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/muhammadaldy198/cobalt-meadow-7318/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

A production-ready formula for maintaining character consistency across AI-generated video scenes, including identity anchors, voice continuity, and quality optimization workflows.

## Description

This entry provides a complete 12-step workflow covering:
- Reference sheet creation with concrete character specifications
- LoRA training parameters for character consistency
- Shot template system with prompt slots for reusable scene generation
- Voice cloning and lip-sync pipeline
- Visual quality enhancement (upscaling, frame interpolation)
- QA checklist and troubleshooting decision tree

The formula includes specific defaults (seed values, learning rates, resolution targets, color codes, timing tolerances) to eliminate guesswork for first-time creators.

## Usage

Run the main script to generate the formula:

```bash
python3 main.py
```

This writes the complete formula to `/output/entry.txt` and prints it to stdout with character count.

## Testing

Run the test suite to verify all requirements:

```bash
python3 test_entry.py
```

The test validates:
- Output file creation at `/output/entry.txt`
- UTF-8 encoding
- Character count within bounds (1-1000, optimal 960-1000)
- Presence of required keywords (seed, LoRA, voice, lip-sync, upscale, negative)
- Content matches expected formula

## Requirements

- Python 3.6+
- No external dependencies

## License

MIT License - see LICENSE file for details.
