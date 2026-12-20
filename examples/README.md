# Examples · 独立运行

From the repository root on Python 3.10+. 在项目根目录运行下列命令。

```sh
python3 skills/music-information-retrieval/scripts/pulse.py examples/before.wav
python3 skills/music-information-retrieval/scripts/pulse.py examples/after.wav
python3 skills/perceptual-audio-evaluation/scripts/abx.py 42 4 ABBA
python3 skills/audio-paper-research/scripts/paired.py examples/scores.csv higher
python3 skills/apple-audio-career/scripts/gaps.py examples/matrix.csv
```

The eight attacks start at 0.0 s and repeat every 0.5 s. Compare the upper partials at 0, 1.5 and 3.5 s. Both audio files and tables are synthetic. 八个音从零秒开始，间隔半秒。比较开头、1.5 秒和 3.5 秒的高频泛音。音频和表格均为合成数据。

For an actual ABX run, use a fresh private seed and preselect the number of trials. Omit ABBA to obtain an operator-only answer key. Play A, B and the assigned hidden X. Collect responses before scoring. 真实听测应预设次数、更换私有种子，省略 ABBA 获取仅供操作者使用的答案。依次播放 A、B 和隐藏的 X，锁定回答后计分。

Use one independent track per scores.csv row. Choose lower for error metrics. In matrix.csv, leave evidence blank for missing items. 指标表每行一首独立曲目，误差指标用 lower。岗位证据缺失时留空。

[English](../README.md) · [中文](../README.zh-CN.md)
