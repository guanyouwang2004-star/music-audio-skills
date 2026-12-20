import json
import math
import random
import sys


def trial(seed, n, answers=None):
    if not 1 <= n <= 500:
        raise ValueError("Expected 1–500 trials")
    rng = random.Random(seed)
    key = "".join(rng.choice("AB") for _ in range(n))
    if answers is None:
        return {"operator_only": key}
    if len(answers) != n or set(answers) - set("AB"):
        raise ValueError("Give one A or B per trial")
    hits = sum(a == b for a, b in zip(key, answers))
    return {"hits": hits, "n": n, "p_one_sided": sum(math.comb(n, k) for k in range(hits, n+1)) / 2**n}


if __name__ == "__main__":
    print(json.dumps(trial(int(sys.argv[1]), int(sys.argv[2]), *sys.argv[3:])))
