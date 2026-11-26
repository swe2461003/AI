# Lab 0 Windows environment check

Verified on 2026-11-26. Paths are relative to the Codex task directory.

| Tool | Verified version or startup | Path |
| --- | --- | --- |
| Conda | conda 26.9.4 | work/miniforge3/Scripts/conda.exe |
| Python | Python 3.11.18 | work/miniforge3/envs/graphene-qe/python.exe |
| Git | git version 2.56.0.windows.1 | Windows installation |
| OpenClaw | OpenClaw 2026.11.3 (847611d) | Windows installation |
| pw.exe | Program PWSCF v.7.5 starts on 26Nov2026 at 20:32:47 | work/quantum-espresso/bin/pw.exe |
| bands.exe | Program BANDS v.7.5 starts on 26Nov2026 at 20:32:55 | work/quantum-espresso/bin/bands.exe |
| dos.exe | Program DOS v.7.5 starts on 26Nov2026 at 20:33: 3 | work/quantum-espresso/bin/dos.exe |

The three QE executables printed their startup banners and waited for input. They were stopped without running an SCF, Bands or DOS calculation.

QE is the native Windows bundle installed alongside the Conda environment. The upstream QE-SSP inputs and pseudopotential hash are recorded in [SOURCES.md](../runs/graphene/SOURCES.md).

## OpenClaw and Telegram verification

- The dedicated graphene agent is configured.
- OpenClaw lists dft-qe, graphene-research, and pymatgen-structure as ready and visible to the graphene agent.
- The live Telegram channel probe reports that the existing bot is running, connected, and works. Its default route points to the main agent.
- Pending: an interactive health-check response from the graphene agent in Telegram, and the GitHub repository URL.

