"""OpenFOAM execution and force-coefficient post-processing."""

from pathlib import Path
import subprocess

import numpy as np


def read_force_coefficients(coefficient_file):
    """Read OpenFOAM forceCoeffs output (time, Cm, Cd, Cl)."""
    rows = []
    with Path(coefficient_file).open("r", encoding="utf-8", errors="replace") as stream:
        for line in stream:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            values = line.split()
            if len(values) < 4:
                continue
            try:
                rows.append([float(value) for value in values[:4]])
            except ValueError:
                continue

    if not rows:
        raise RuntimeError(
            f"No numeric force-coefficient records found in {coefficient_file}"
        )
    return np.asarray(rows, dtype=float)


def run_openfoam_case(case_dir, protected_case_dirs=(), final_fraction=0.20):
    """Run an OpenFOAM case and return final and final-window coefficients.

    The function checks the solver process exit code and the presence of
    forceCoeffs output. It does not claim that residuals or forces have
    converged; convergence assessment must be performed separately.
    """
    case_dir = Path(case_dir).resolve()
    protected = {Path(path).resolve() for path in protected_case_dirs}

    if case_dir in protected:
        raise ValueError(f"Refusing to run protected reference case: {case_dir}")
    if not case_dir.is_dir():
        raise FileNotFoundError(f"Case directory does not exist: {case_dir}")
    if not (0.0 < final_fraction <= 1.0):
        raise ValueError("final_fraction must be in the interval (0, 1].")

    log_path = case_dir / "log.foamRun"
    with log_path.open("w", encoding="utf-8") as log_file:
        process = subprocess.run(
            ["foamRun", "-solver", "incompressibleFluid"],
            cwd=case_dir,
            stdout=log_file,
            stderr=subprocess.STDOUT,
            text=True,
            check=False,
        )

    if process.returncode != 0:
        tail = log_path.read_text(errors="replace").splitlines()[-30:]
        raise RuntimeError(
            "OpenFOAM failed with return code "
            f"{process.returncode}. Last log lines:\n" + "\n".join(tail)
        )

    candidates = list(
        case_dir.glob("postProcessing/forceCoeffs1/**/forceCoeffs.dat")
    )
    candidates += list(
        case_dir.glob("postProcessing/forceCoeffs1/**/coefficient.dat")
    )
    if not candidates:
        raise FileNotFoundError(
            f"No forceCoeffs output found below {case_dir / 'postProcessing'}"
        )

    coefficient_file = max(candidates, key=lambda path: path.stat().st_mtime)
    data = read_force_coefficients(coefficient_file)

    final_time, cm, cd, cl = data[-1, :4]
    window_count = max(1, int(np.ceil(len(data) * final_fraction)))
    window = data[-window_count:, 1:4]  # Cm, Cd, Cl

    cm_mean, cd_mean, cl_mean = np.mean(window, axis=0)
    cm_std, cd_std, cl_std = np.std(window, axis=0)

    log_text = log_path.read_text(encoding="utf-8", errors="replace")
    k_bounding_messages = sum(
        "bounding k" in line.lower() for line in log_text.splitlines()
    )

    return {
        "solver_time_index": float(final_time),
        "Cl_final": float(cl),
        "Cd_final": float(cd),
        "Cm_final": float(cm),
        "Cl_last20_mean": float(cl_mean),
        "Cd_last20_mean": float(cd_mean),
        "Cm_last20_mean": float(cm_mean),
        "Cl_last20_std": float(cl_std),
        "Cd_last20_std": float(cd_std),
        "Cm_last20_std": float(cm_std),
        "k_bounding_messages": int(k_bounding_messages),
        "coefficient_file": str(coefficient_file),
        "solver_log": str(log_path),
    }
