# Automated Airfoil Multiphysics Optimisation

A Python-based project for automating airfoil geometry generation, meshing and CFD analysis. The current implementation focuses on the CFD workflow; structural analysis, radar-cross-section modelling and multiphysics optimisation are longer-term extensions.

## Notebooks

- [Main.ipynb](notebooks/Main.ipynb) – primary workflow: NACA 4-digit geometry, Gmsh C-grid mesh generation, OpenFOAM case setup and execution, force-coefficient extraction, and sweep configuration.
- [Development.ipynb](notebooks/Development.ipynb) – experimental solver tests and debugging. **Development = debugging, not clean.** It is not the recommended starting point.

The main notebook currently selects **NACA 0009 at 0° angle of attack**. Ten candidate airfoils are defined, but the full set has not yet been run.

## Requirements

The workflow is developed for Linux/WSL and uses:

- OpenFOAM Foundation **v14** (including `foamRun`, `gmshToFoam` and `checkMesh`)
- Gmsh, with its Python API available as `gmsh`
- Python 3 with `numpy`, `matplotlib` and `jupyterlab`
- `pandas` is also used in the development notebook

Install the Python packages in the environment used by Jupyter:

```bash
python -m pip install numpy matplotlib gmsh jupyterlab pandas
```

OpenFOAM is a separate system installation; make sure its environment is loaded before starting Jupyter so that `foamRun`, `gmshToFoam` and `checkMesh` are available on `PATH`.

By default, cases and generated meshes are written under `~/openfoam_project_main_case`. To use another location, set `OPENFOAM_PROJECT_ROOT` before launching Jupyter, for example:

```bash
export OPENFOAM_PROJECT_ROOT="$HOME/my_openfoam_project"
```

Then open and run [Main.ipynb](notebooks/Main.ipynb) from top to bottom. Existing sweep folders are protected from accidental overwrite; change the sweep name before rerunning into an existing location.

## Recorded CFD result

One completed steady run is currently recorded for NACA 0009 at 0°:

| Parameter | Value |
|---|---:|
| Freestream velocity | 30 m/s |
| Density | 1.225 kg/m³ |
| Chord | 1 m |
| Reynolds number | 2.054 × 10⁶ |
| Final lift coefficient, CL | 0.0000452 |
| Final drag coefficient, CD | 0.0086023 |
| Final moment coefficient, Cm | 0.0000230 |
| Final-20% mean CL | -0.0000609 |
| Final-20% mean CD | 0.0086030 |
| Final-20% mean Cm | 0.0000227 |

Mesh and solver diagnostics from this run:

- `checkMesh` was run; the recorded mesh check reported **25 skewed cells**. This is a diagnostic to review, not a claim of a fully clean mesh.
- OpenFOAM reported **0 k-bounding messages** in the solver log.

The result is preliminary and represents one case only. It is not a mesh-independence or experimental-validation claim. The near-zero lift is consistent with the symmetric airfoil at zero angle of attack; the difference between the final coefficient and final-20% mean should be considered when assessing stability. The CSV is available at [results/steady_naca0009_aoa0.csv](results/steady_naca0009_aoa0.csv).

## Repository structure

- `notebooks/` – primary and development notebooks.
- `src/` – reusable Python modules being separated from the notebooks.
- `results/` – selected, traceable outputs.

## Next steps

Stabilise the sweep and CSV pipeline, validate the CFD setup, expand the dataset, then investigate surrogate modelling and optimisation. CalculiX-based structural analysis and RCS modelling are planned extensions; they are not implemented yet.
