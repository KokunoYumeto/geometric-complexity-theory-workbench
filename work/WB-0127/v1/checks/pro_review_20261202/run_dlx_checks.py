#!/usr/bin/env python3
"""GPT-6 Astra Pro (OpenAI), 2026-12-02; CC0 1.0.

Portable offline runner for /root/p01_math's independent DLX implementation.
It preserves the original receipts and writes fresh runs under dlx_replay/.
Python standard library and a C++17 compiler are the only requirements.
"""
import datetime
import hashlib
import json
import pathlib
import subprocess
import tempfile
import time


HERE = pathlib.Path(__file__).resolve().parent


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def utc():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def main():
    source = HERE / "count_cubic_dlx.cpp"
    data = HERE / "cubic_hypergraph_dlx.txt"
    out = HERE / "dlx_replay"
    out.mkdir(exist_ok=True)
    references = {
        row["n"]: row for row in json.loads((HERE / "cubic_results.json").read_text())["cases"]
    }
    results = []
    with tempfile.TemporaryDirectory(prefix="powersum-dlx-") as directory:
        executable = pathlib.Path(directory) / "count_cubic_dlx"
        flags = ["-std=c++17", "-O3", "-DNDEBUG", "-Wall", "-Wextra", "-Wpedantic"]
        build = subprocess.run(["g++", *flags, str(source), "-o", str(executable)],
                               capture_output=True, text=True)
        build_receipt = {
            "utc": utc(),
            "compiler": subprocess.check_output(["g++", "--version"], text=True),
            "flags": flags, "source_sha256": sha(source), "input_sha256": sha(data),
            "exit_code": build.returncode, "stdout": build.stdout, "stderr": build.stderr,
        }
        (out / "build_receipt.json").write_text(json.dumps(build_receipt, indent=2) + "\n")
        build.check_returncode()
        executable_sha = sha(executable)
        for n in (11, 15, 18, 20, 21, 22):
            started = utc()
            clock_start = time.monotonic()
            with (out / f"dlx_n{n}.log").open("w") as log:
                run = subprocess.run([str(executable), str(data), str(n)],
                                     stdout=subprocess.PIPE, stderr=log, text=True)
            receipt = {"n": n, "started_utc": started, "finished_utc": utc(),
                       "wall_seconds": time.monotonic() - clock_start,
                       "exit_code": run.returncode, "source_sha256": sha(source),
                       "input_sha256": sha(data), "executable_sha256": executable_sha}
            (out / f"dlx_n{n}_receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
            run.check_returncode()
            result = json.loads(run.stdout)
            (out / f"dlx_n{n}.json").write_text(json.dumps(result, indent=2) + "\n")
            ref = references[n]
            assert result["matching_count"] == ref["perfect_matchings"]
            assert result["unordered_factorizations"] == ref["unordered_decompositions"]
            assert result["signed_wedge_count"] == ref["signed_wedge"]
            receipt["result"] = result
            results.append(receipt)
            print(json.dumps(result), flush=True)
    summary = {"utc": utc(), "status": "PASS", "source_sha256": sha(source),
               "input_sha256": sha(data), "results": results,
               "scope": "Fresh executions of the separately written DLX code; exact agreement with both recorded sign algorithms."}
    (out / "replay_receipt.json").write_text(json.dumps(summary, indent=2) + "\n")
    print("ALL SIX DLX REPLAYS PASS; original DLX receipts preserved.", flush=True)


if __name__ == "__main__":
    main()
