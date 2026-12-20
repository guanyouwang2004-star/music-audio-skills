![Music Audio Skills](docs/cover.svg)

[![Tests](https://github.com/guanyouwang2004-star/music-audio-skills/actions/workflows/tests.yml/badge.svg)](https://github.com/guanyouwang2004-star/music-audio-skills/actions/workflows/tests.yml) [![Version](https://img.shields.io/github/v/release/guanyouwang2004-star/music-audio-skills)](https://github.com/guanyouwang2004-star/music-audio-skills/releases/latest) [![MIT](https://img.shields.io/badge/license-MIT-128675)](LICENSE) [![Downloads](https://img.shields.io/github/downloads/guanyouwang2004-star/music-audio-skills/total)](https://github.com/guanyouwang2004-star/music-audio-skills/releases)

[简体中文](README.zh-CN.md) · [ZIP v1.1.0](https://github.com/guanyouwang2004-star/music-audio-skills/releases/download/v1.1.0/music-audio-skills-v1.1.0.zip) · [Feedback / 反馈](https://github.com/guanyouwang2004-star/music-audio-skills/issues/new?template=feedback.md)

# Music Audio Skills

Listen to an eight-note phrase before and after low-pass filtering. Check whether the pulse stays at 120 BPM, then explore blind scoring, paired metrics and portfolio evidence.

**[A · Original](examples/before.wav)　 /　 [B · Filtered](examples/after.wav)**

Compare the brightness of the fourth note at 1.5 s. Both clips use 16 kHz mono PCM16. B uses a one-pole low-pass (900 Hz design parameter) and global RMS matching. RMS matching cannot guarantee equal perceived loudness.

## Run the demo

Download the ZIP, extract it, then run in the extracted folder with Python 3.10+. All four helpers run offline with the standard library.

```sh
python3 -B -m unittest -v
python3 -B examples/demo.py
```

The second command regenerates both WAVs in demo-output/ and prints JSON. Pass a different output directory to keep an earlier run.

## Install and verify

Inspect and copy one or more folders under [skills](skills) into ~/.codex/skills/ without overwriting existing files. Start a new session and use the prompts below. Skill instructions are in Chinese. The helpers also run independently.

| Prompt | Expected demo result and scope |
|---|---|
| [$music-information-retrieval](skills/music-information-retrieval/SKILL.md) Check the beat grid | 8 onsets in both clips, 120 BPM. Regular pulses only, first 60 s. |
| [$perceptual-audio-evaluation](skills/perceptual-audio-evaluation/SKILL.md) Score an ABX session | Simulated ABBA, 3/4, one-sided p = 0.3125. No human trials or playback. |
| [$audio-paper-research](skills/audio-paper-research/SKILL.md) Compare paired scores | Synthetic scores, mean improvement +1. Three tracks cannot support a general claim. |
| [$apple-audio-career](skills/apple-audio-career/SKILL.md) Audit project evidence | Mock matrix lacks C++ and listening evidence. Independent of Apple. |

## How the examples connect

```text
examples/demo.py
  ├─ synth → A / low-pass → B → pulse.py → BPM
  ├─ simulated answers → abx.py → p
  ├─ scores.csv → paired.py → Δ + bootstrap
  └─ matrix.csv → gaps.py → evidence gaps
```

[Examples · 示例](examples/README.md) · [Changes · 更新](CHANGELOG.md) · [Roadmap · 规划](ROADMAP.md) · [Contribute · 贡献](CONTRIBUTING.md) · [Cite · 引用](CITATION.cff) · [MIT](LICENSE)

Keep copyright and permission notices with copies or substantial portions. No telemetry, recordings from users, models or training sets are included.
