![Music Audio Skills](docs/cover.svg)

[![Tests](https://github.com/guanyouwang2004-star/music-audio-skills/actions/workflows/tests.yml/badge.svg)](https://github.com/guanyouwang2004-star/music-audio-skills/actions/workflows/tests.yml) [![Version](https://img.shields.io/github/v/release/guanyouwang2004-star/music-audio-skills)](https://github.com/guanyouwang2004-star/music-audio-skills/releases/latest) [![MIT](https://img.shields.io/badge/license-MIT-128675)](LICENSE) [![Downloads](https://img.shields.io/github/downloads/guanyouwang2004-star/music-audio-skills/total)](https://github.com/guanyouwang2004-star/music-audio-skills/releases)

[English](README.md) · [ZIP v1.1.0](https://github.com/guanyouwang2004-star/music-audio-skills/releases/download/v1.1.0/music-audio-skills-v1.1.0.zip) · [Feedback / 反馈](https://github.com/guanyouwang2004-star/music-audio-skills/issues/new?template=feedback.md)

# Music Audio Skills

先听同一段八音旋律经过低通滤波前后的变化，检查速度能否保持在 120 BPM，再运行盲听计分、配对分析与作品证据检查。

**[A · 原始音频](examples/before.wav)　 /　 [B · 滤波后](examples/after.wav)**

留意 1.5 秒处第四个音的明亮度。两段均为 16 kHz 单声道 PCM16。B 使用一阶低通，设计参数为 900 Hz，并匹配全段 RMS。实际感知响度仍可能不同。

## 运行演示

下载并解压 ZIP，在解压目录用 Python 3.10 以上版本运行。四个脚本仅依赖标准库，支持离线使用。

```sh
python3 -B -m unittest -v
python3 -B examples/demo.py
```

第二条命令在 demo-output/ 中重新生成两个 WAV 文件并打印 JSON。可在命令末尾指定其他输出目录保留旧结果。

## 安装与验收

检查并将 [skills](skills) 下所需的子目录复制到 ~/.codex/skills/，保留已有文件。新开会话使用下列提示。技能说明为中文，脚本可单独运行。

| 提示词 | 预期结果与边界 |
|---|---|
| [$music-information-retrieval](skills/music-information-retrieval/SKILL.md) 检查鼓点位置 | 两段均为 8 个起音、120 BPM。仅适合稳定脉冲，最多分析前 60 秒。 |
| [$perceptual-audio-evaluation](skills/perceptual-audio-evaluation/SKILL.md) 计算 ABX 得分 | 模拟回答 ABBA，命中 3/4，单侧 p = 0.3125。无真人听测，脚本不负责播放。 |
| [$audio-paper-research](skills/audio-paper-research/SKILL.md) 比较逐曲指标 | 三首模拟曲目平均改善 +1，不能推断真实模型效果。 |
| [$apple-audio-career](skills/apple-audio-career/SKILL.md) 检查岗位证据 | 模拟表缺少 C++ 与听测证据。项目与 Apple 无隶属关系。 |

## 示例架构

```text
examples/demo.py
  ├─ synth → A / low-pass → B → pulse.py → BPM
  ├─ simulated answers → abx.py → p
  ├─ scores.csv → paired.py → Δ + bootstrap
  └─ matrix.csv → gaps.py → evidence gaps
```

[Examples · 示例](examples/README.md) · [Changes · 更新](CHANGELOG.md) · [Roadmap · 规划](ROADMAP.md) · [Contribute · 贡献](CONTRIBUTING.md) · [Cite · 引用](CITATION.cff) · [MIT](LICENSE)

分发副本或实质性部分时保留版权与许可声明。项目不含遥测、用户录音、模型或训练集。
