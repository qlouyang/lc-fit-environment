"""Quick sanity check for the lc-fit teaching environment."""

import importlib.metadata
import sys
import warnings

warnings.filterwarnings("ignore", message="pkg_resources is deprecated")

PACKAGES = [
    ("numpy", "numpy"),
    ("scipy", "scipy"),
    ("matplotlib", "matplotlib"),
    ("h5py", "h5py"),
    ("batman", "batman-package"),
    ("emcee", "emcee"),
    ("corner", "corner"),
    ("exotic_ld", "exotic-ld"),
    ("tqdm", "tqdm"),
    ("threadpoolctl", "threadpoolctl"),
    ("ipykernel", "ipykernel"),
]


def main() -> None:
    print(f"Python: {sys.version.split()[0]}")
    failed = []
    for mod_name, dist_name in PACKAGES:
        try:
            __import__(mod_name)
            ver = importlib.metadata.version(dist_name)
            print(f"  [OK] {dist_name} ({ver})")
        except Exception as exc:
            print(f"  [FAIL] {dist_name}: {exc}")
            failed.append(dist_name)

    if failed:
        print(f"\nMissing or broken packages: {', '.join(failed)}")
        sys.exit(1)

    # Minimal batman runtime check
    import batman
    import numpy as np

    params = batman.TransitParams()
    params.t0 = 0.0
    params.per = 4.0552941
    params.rp = 0.145
    params.a = 11.390
    params.inc = 87.75
    params.ecc = 0.0
    params.w = 90.0
    params.u = [0.1, 0.2]
    params.limb_dark = "quadratic"
    t = np.linspace(-0.05, 0.05, 21)
    flux = batman.TransitModel(params, t, nthreads=1).light_curve(params)
    assert np.isfinite(flux).all() and flux.min() < 1.0

    print("\nAll checks passed! The lc-fit environment is ready.")


if __name__ == "__main__":
    main()
