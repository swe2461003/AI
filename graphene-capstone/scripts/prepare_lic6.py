from math import sqrt
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / "runs" / "superconductivity"
CARBON = [(1, 0), (1, 1), (0, 1), (2, 0), (2, 2), (0, 2)]


def prepare(name, a, c, kz, dense_kz):
    folder = BASE / name
    (folder / "tmp").mkdir(parents=True, exist_ok=True)
    carbon = "\n".join(f"C {x/3:.10f} {y/3:.10f} 0.5" for x, y in CARBON)
    cards = f"""CELL_PARAMETERS angstrom
{a:.10f} 0 0
{-a/2:.10f} {a*sqrt(3)/2:.10f} 0
0 0 {c}
ATOMIC_SPECIES
C 12.011 C.pz-hgh.UPF
Li 6.94 Li.pz-hgh.UPF
ATOMIC_POSITIONS crystal
{carbon}
Li 0 0 {(0.5 + 1.83/c) % 1:.10f}
"""
    meshes = {
        "scf": f"automatic\n14 14 {kz} 0 0 0",
        "bands": "crystal_b\n4\n0 0 0 40\n0.5 0 0 40\n0.3333333333 0.3333333333 0 40\n0 0 0 1",
        "nscf": f"automatic\n40 40 {dense_kz} 0 0 0",
    }
    for calculation, mesh in meshes.items():
        (folder / f"{calculation}.in").write_text(f"""&CONTROL
 calculation='{calculation}', prefix='lic6', outdir='./tmp', pseudo_dir='../pseudo'
/
&SYSTEM
 ibrav=0, nat=7, ntyp=2, ecutwfc=65, ecutrho=260, nbnd=24,
 occupations='smearing', smearing='mv', degauss=0.01, input_dft='LDA'
/
&ELECTRONS
 conv_thr=1.0d-9, mixing_beta=0.3
/
{cards}K_POINTS {mesh}
""", encoding="ascii")
    post = {
        "bands_pp": "&BANDS prefix='lic6', outdir='./tmp', filband='lic6.bands', lsym=.false. /",
        "dos": "&DOS prefix='lic6', outdir='./tmp', fildos='lic6.dos', DeltaE=0.02, degauss=0.005 /",
        "projwfc": "&PROJWFC prefix='lic6', outdir='./tmp', filproj='lic6.proj', filpdos='lic6.pdos' /",
        "gamma": "LiC6 Gamma phonon\n&INPUTPH prefix='lic6', outdir='./tmp', fildyn='lic6.gamma.dyn', tr2_ph=1.0d-12, ldisp=.false. /\n0 0 0",
    }
    for filename, content in post.items():
        (folder / f"{filename}.in").write_text(content + "\n", encoding="ascii")
    print(f"Prepared {folder.relative_to(BASE)}")


if __name__ == "__main__":
    (BASE / "pseudo").mkdir(parents=True, exist_ok=True)
    prepare("bulk-lic6", 4.29, 3.66, 8, 16)
    prepare("mono-lic6", 4.26, 20.0, 1, 1)

