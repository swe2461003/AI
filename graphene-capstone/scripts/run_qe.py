import argparse
import hashlib
import os
from pathlib import Path
import shutil
import subprocess

from prepare_lic6 import BASE

STEPS = [
    ("pw.x", "scf"), ("pw.x", "bands"), ("bands.x", "bands_pp"),
    ("pw.x", "nscf"), ("dos.x", "dos"), ("projwfc.x", "projwfc"),
]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--bin-dir", type=Path)
    parser.add_argument("--gamma", action="store_true")
    args = parser.parse_args()
    search_path = os.environ.get("PATH", "")
    if args.bin_dir:
        search_path = str(args.bin_dir.resolve()) + os.pathsep + search_path
    steps = STEPS + ([("ph.x", "gamma")] if args.gamma else [])
    executables = {
        program: shutil.which(program, path=search_path) or
        shutil.which(program.removesuffix(".x") + ".exe", path=search_path)
        for program, _ in steps
    }
    missing = [name for name, path in executables.items() if path is None]
    if missing:
        parser.exit(1, f"Missing Quantum ESPRESSO programs: {', '.join(missing)}\n")
    for name in ("C.pz-hgh.UPF", "Li.pz-hgh.UPF"):
        file = BASE / "pseudo" / name
        if not file.is_file():
            parser.exit(1, f"Missing pseudopotential: {file}\n")
        print(f"{hashlib.sha256(file.read_bytes()).hexdigest()}  {name}")

    environment = dict(os.environ, PATH=search_path)
    environment.setdefault("OMP_NUM_THREADS", "1")
    for system in ("bulk-lic6", "mono-lic6"):
        folder = BASE / system
        (folder / "tmp").mkdir(exist_ok=True)
        system_steps = STEPS
        if args.gamma and system == "mono-lic6":
            system_steps = STEPS[:1] + [("ph.x", "gamma")] + STEPS[1:]
        for program, step in system_steps:
            print(f"{system} / {step}", flush=True)
            output = folder / f"{step}.out"
            with output.open("wb") as stream:
                result = subprocess.run(
                    [executables[program], "-in", f"{step}.in"],
                    cwd=folder, stdout=stream, stderr=subprocess.STDOUT, env=environment,
                )
            log = output.read_text(encoding="utf-8", errors="replace")
            if result.returncode or "JOB DONE" not in log or (step == "scf" and "convergence has been achieved" not in log):
                parser.exit(1, f"Calculation failed or unconverged. See {output}\n")


if __name__ == "__main__":
    main()

