# Music Audio Skills

Four independent Codex skills for music analysis, listening experiments, paper replication and audio career planning. Skill instructions are in Chinese. Python helpers use the standard library, run locally and print JSON. No telemetry, API keys, models or audio uploads.

## Quick start / 快速开始

[Download v1.0.0](https://github.com/guanyouwang2004-star/music-audio-skills/releases/download/v1.0.0/music-audio-skills-v1.0.0.zip) and extract it. Run these checks from the extracted folder with Python 3.10 or later.

```sh
python3 -B -m unittest -v
python3 skills/perceptual-audio-evaluation/scripts/abx.py 42 20
```

Inspect the files, then copy any desired folder from [skills](skills) to your Codex skills directory, typically ~/.codex/skills/. Keep its folder name and avoid overwriting existing skills. Start a new session and use the corresponding prompt.

| Skill | Try this | Boundary |
|---|---|---|
| [music-information-retrieval](skills/music-information-retrieval/SKILL.md) | 用 $music-information-retrieval 检查鼓点速度与倍速歧义 | PCM16 WAV pulse baseline, first 60 seconds. No automatic key or genre model |
| [perceptual-audio-evaluation](skills/perceptual-audio-evaluation/SKILL.md) | 用 $perceptual-audio-evaluation 设计修复前后的 ABX 实验 | Operator key and scoring only. Playback is separate |
| [audio-paper-research](skills/audio-paper-research/SKILL.md) | 用 $audio-paper-research 核对音乐补全论文并比较逐曲指标 | Local paired CSV analysis. Literature retrieval uses the host agent |
| [apple-audio-career](skills/apple-audio-career/SKILL.md) | 用 $apple-audio-career 对照一份职位与项目证据 | Local evidence checklist. Independent, unaffiliated with Apple |

## Feedback / 反馈与验收

Use the [feedback form](https://github.com/guanyouwang2004-star/music-audio-skills/issues/new?template=feedback.md). Include the commit, input format, reproducible steps and expected result. Share synthetic samples only. Never post private recordings or personal application material.

For defects, keep the smallest failing case, add a property test across related inputs, verify failure on the previous version and run the full suite after fixing. For sound preferences, compare level-matched blind examples before changing defaults. Record the issue and verification in the change description. Downloads alone do not measure listening quality.

## License

[MIT](LICENSE). Keep the copyright and permission notices with copies or substantial portions. This release includes no audio recordings, datasets or model weights.
