# Automated Airfoil Multiphysics Optimisation

A Python-based project to automate airfoil geometry generation, meshing and CFD analysis, with the longer-term aim of exploring aerodynamic, structural and radar-cross-section trade-offs.

## Current workflow

- Generate four-digit NACA airfoil coordinates in Python.
- Create a C-grid mesh with Gmsh.
- Set up and run steady incompressible CFD cases in OpenFOAM.
- Extract lift, drag and pitching-moment coefficients, plus selected solver diagnostics.
- Configure airfoil and angle-of-attack sweeps.

The current test configuration runs **NACA 0009 at 0° angle of attack**. Ten candidate airfoils are defined in the notebook, but the full set has not yet been run.

## Latest recorded result

One completed steady CFD run is currently recorded for NACA 0009:

| Parameter | Value |
|---|---:|
| Angle of attack | 0° |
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
| k-bounding messages | 0 |

This is a preliminary single-case result, not yet a mesh-independence or experimental-validation claim. The near-zero lift is consistent with the symmetric airfoil and zero-angle test condition; the difference between the final value and the final-20% mean should be considered when assessing stability.

## Repository layout

- `notebooks/Main.ipynb` – primary workflow.
- `notebooks/Development.ipynb` – experimental and debugging work.
- `src/` – reusable Python modules being separated from the notebooks.
- `results/` – selected, traceable outputs.
- `docs/` – setup, decisions and validation notes.

## Tools

Python · Jupyter · Gmsh · OpenFOAM

## Next steps

Stabilise the sweep and CSV pipeline, validate the CFD setup, expand the dataset, then investigate surrogate modelling and optimisation. CalculiX-based structural analysis and RCS modelling are planned extensions; they are not implemented yet.

