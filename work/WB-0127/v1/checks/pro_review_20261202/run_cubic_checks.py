#!/usr/bin/env python3
"""GPT-6 Astra Pro (OpenAI), 2026-12-02; CC0 1.0.

Build and run the two exact algorithms on all explicitly identified inputs.
Only Python's standard library and a C++20 compiler are required. No network.
"""
import concurrent.futures
import datetime
import hashlib
import json
import pathlib
import subprocess
import tempfile
import time


HERE = pathlib.Path(__file__).resolve().parent
ROWS = (11, 15, 18, 20, 21, 22)


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def main():
    source = HERE / "count_cubic.cpp"
    hypergraph = HERE / "cubic_hypergraph.txt"
    source_sha = hashlib.sha256(source.read_bytes()).hexdigest()
    input_sha = hashlib.sha256(hypergraph.read_bytes()).hexdigest()
    with tempfile.TemporaryDirectory(prefix="powersum-cubic-") as temporary:
        exe = pathlib.Path(temporary) / "count_cubic"
        compile_command = ["g++", "-O3", "-std=c++20", str(source), "-o", str(exe)]
        build = subprocess.run(compile_command, capture_output=True, text=True)
        (HERE / "build_receipt.json").write_text(json.dumps({
            "utc": now(), "compiler": subprocess.check_output(["g++", "--version"], text=True),
            "command": ["g++", "-O3", "-std=c++20", "count_cubic.cpp", "-o", "<temporary executable>"],
            "source_sha256": source_sha, "input_sha256": input_sha,
            "exit_code": build.returncode, "stdout": build.stdout, "stderr": build.stderr,
        }, indent=2) + "\n")
        build.check_returncode()

        def mode_runs(mode):
            results = []
            for n in ROWS:
                stem = HERE / f"cubic_n{n}_{mode}"
                receipt = {"started_utc": now(), "n": n, "algorithm": mode,
                           "input": "first n groups of four triples in cubic_hypergraph.txt",
                           "source_sha256": source_sha, "input_sha256": input_sha,
                           "status": "RUNNING"}
                receipt_path = pathlib.Path(str(stem) + "_receipt.json")
                receipt_path.write_text(json.dumps(receipt, indent=2) + "\n")
                start = time.monotonic()
                with pathlib.Path(str(stem) + ".log").open("w") as error_log:
                    run = subprocess.run([str(exe), str(hypergraph), str(n), mode],
                                         stdout=subprocess.PIPE, stderr=error_log, text=True)
                receipt.update({"finished_utc": now(), "wall_seconds": time.monotonic() - start,
                                "exit_code": run.returncode,
                                "status": "PASS" if run.returncode == 0 else "FAILED"})
                receipt_path.write_text(json.dumps(receipt, indent=2) + "\n")
                run.check_returncode()
                result = json.loads(run.stdout)
                pathlib.Path(str(stem) + ".json").write_text(json.dumps(result, indent=2) + "\n")
                results.append(result)
                print(json.dumps(result), flush=True)
            return results

        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
            runs = dict(zip(("wedge", "colour"), pool.map(mode_runs, ("wedge", "colour"))))

    paired = []
    for wedge, colour in zip(runs["wedge"], runs["colour"]):
        assert wedge["n"] == colour["n"]
        for field in ("edges", "regular_degree", "perfect_matchings", "unordered_decompositions", "P_at_power_sum"):
            assert wedge[field] == colour[field], (wedge["n"], field)
        assert wedge["signed_decompositions"] * wedge["global_sign_P_vs_wedge"] == colour["signed_decompositions"]
        paired.append({"n": wedge["n"], "perfect_matchings": wedge["perfect_matchings"],
                       "unordered_decompositions": wedge["unordered_decompositions"],
                       "signed_wedge": wedge["signed_decompositions"],
                       "signed_colour": colour["signed_decompositions"],
                       "global_sign": wedge["global_sign_P_vs_wedge"],
                       "P_at_power_sum": wedge["P_at_power_sum"]})
    main_case = paired[-1]
    assert main_case["n"] == 22 and main_case["perfect_matchings"] == 336
    assert main_case["unordered_decompositions"] == 8564818
    assert abs(main_case["signed_wedge"]) == abs(main_case["signed_colour"]) == 2690
    (HERE / "cubic_results.json").write_text(json.dumps({
        "finished_utc": now(), "status": "PASS", "source_sha256": source_sha,
        "input_sha256": input_sha, "cases": paired,
        "provenance": "Independent implementations of two formulas after reading submitted proof; no external program was found or replayed.",
    }, indent=2) + "\n")
    print("ALL SIX IDENTIFIED INPUTS: both exact algorithms agree; printed n=22 claims reproduced.", flush=True)


if __name__ == "__main__":
    main()
