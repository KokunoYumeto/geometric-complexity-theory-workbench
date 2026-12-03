import random, subprocess, json, time, sys
from search12 import ALL, T, mask, unionmatchings, build
rng = random.Random(11); t0 = time.time()
for n in range(21, 31):
    ok = False
    for trial in range(8):
        b = build(n, rng, tries=80)
        if b is None: print("n", n, "no build", flush=True); continue
        E, ch = b
        inp = "%d\n" % n + "\n".join(" ".join(map(str, T[i])) for a in ch for i in ALL[a])
        try:
            out = subprocess.run(["./sc.exe", "400000000"], input=inp, capture_output=True, text=True, timeout=400).stdout.strip()
        except subprocess.TimeoutExpired: out = "timeout"
        print(out, "%.0fs" % (time.time()-t0), flush=True)
        if "complete" in out and not out.endswith("signed 0"):
            open("in_%d.txt" % n, "w", newline="\n").write(inp+"\n"); open("out_%d.txt" % n, "w", newline="\n").write(out+"\n"); ok = True; break
        if "LIMIT" in out or out == "timeout": break
    if not ok: print("stopped at", n); break
    if time.time()-t0 > 540: break
