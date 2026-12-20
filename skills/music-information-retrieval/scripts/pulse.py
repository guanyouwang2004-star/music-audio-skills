"""Energy-onset baseline for regular isolated beats in PCM16 WAV."""
import array
import json
import statistics
import sys
import wave


def analyze(path):
    with wave.open(str(path), "rb") as f:
        sr, ch = f.getframerate(), f.getnchannels()
        if f.getsampwidth() != 2 or not (8000 <= sr <= 192000 and 1 <= ch <= 8):
            raise ValueError("Expected 8–192 kHz PCM16, 1–8 channels")
        hop = round(sr / 100)
        levels = []
        for _ in range(60 * sr // hop):
            block = array.array("h", f.readframes(hop))
            if not block:
                break
            if sys.byteorder == "big":
                block.byteswap()
            levels.append(sum(map(abs, block)) / (hop * ch))
    gate = max(levels, default=0) * 0.18
    beats = []
    for i, level in enumerate(levels):
        t = i * hop / sr
        if level > gate and (not i or levels[i-1] <= gate) and (not beats or t - beats[-1] > .18):
            beats.append(t)
    gaps = [b-a for a, b in zip(beats, beats[1:])]
    period = statistics.median(gaps) if len(gaps) >= 3 else None
    stable = period and max(abs(g-period) for g in gaps) <= .12 * period
    return {"onsets_s": beats, "pulse_bpm": round(60 / period, 2) if stable else None}


if __name__ == "__main__":
    print(json.dumps(analyze(sys.argv[1])))
