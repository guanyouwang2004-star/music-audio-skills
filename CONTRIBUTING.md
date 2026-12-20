# Contributing · 参与贡献

1. Search [Issues](https://github.com/guanyouwang2004-star/music-audio-skills/issues) for an existing report. Include version, OS, Python, command, seed and expected vs actual output. 先查重，再写明环境、版本、命令、随机种子和预期差异。
2. For audio, include sample rate, channel layout and timestamps. Use synthetic fixtures only. Never attach credentials, personal documents or private recordings. 音频问题请注明采样率、声道和时间点，仅提交合成样例，删除凭据和私人资料。
3. Fork and branch. Keep the patch focused. For each bug keep a minimal failing example plus a seeded property test. Demonstrate the old failure and new pass. 每个缺陷都要保留最小反例和固定种子的属性测试，在旧版复现并在新版验证。
4. Run the commands below. Include the results and platform in your PR. For listening claims give anonymized methods, level controls and limitations. 更新中英文说明并在 PR 中附运行结果。听测需注明匿名方法、音量控制和局限。

```sh
python3 -B -m unittest -v
python3 -B examples/demo.py
```

Keep runtime helpers offline and standard-library only. Preserve existing command arguments and JSON fields. 运行脚本仅使用标准库，保留原有参数和 JSON 字段。
