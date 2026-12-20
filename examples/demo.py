"""Generate two original, RMS-matched PCM16 examples and run all four helpers."""
import json
import math
from pathlib import Path
import subprocess
import sys
import struct
import wave

ROOT = Path(__file__).resolve().parents[1]
SR = 16000
NOTES = (220, 329.63, 440, 523.25, 493.88, 392, 329.63, 246.94)


def synth():
    for hz in NOTES:
        for i in range(SR // 2):
            t = i / SR
            env = min(1, t * 250) * math.exp(-12*t) * min(1, (0.5-t)*50)
            angle = math.tau * hz * t
            yield round(11500 * env * (math.sin(angle) + .46*math.sin(11*angle)))


def lowpass(samples, hz=900):
    alpha = -math.expm1(-math.tau * hz / SR)
    state = 0.
    for x in samples:
        state += alpha * (x - state)
        yield state


def rms(samples):
    return math.sqrt(sum(x*x for x in samples)/len(samples))


def render(folder):
    folder.mkdir(exist_ok=True, parents=True)
    a = list(synth())
    raw = list(lowpass(a))
    gain = rms(a)/rms(raw)
    b = [round(x*gain) for x in raw]
    for name, data in (("before", a), ("after", b)):
        with wave.open(str(folder / (name+".wav")), "wb") as f:
            f.setparams((1, 2, SR, 0, "NONE", ""))
            f.writeframes(struct.pack(f"<{len(data)}h", *data))
    return a, b


def example(name, *args):
    script = next((ROOT/"skills").glob(f"*/scripts/{name}.py"))
    return json.loads(subprocess.check_output([sys.executable, str(script), *args]))


if __name__ == "__main__":
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT/"demo-output"
    render(folder)
    data = ROOT/"examples"
    print(json.dumps(dict(before=example("pulse", folder/"before.wav"),
                          after=example("pulse", folder/"after.wav"),
                          simulated_abx=example("abx", "42", "4", "ABBA"),
                          paired=example("paired", data/"scores.csv", "higher"),
                          gaps=example("gaps", data/"matrix.csv")), indent=2))
