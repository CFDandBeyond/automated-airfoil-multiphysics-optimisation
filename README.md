# Automated Airfoil Multiphysics Optimisation

An evolving Python-based framework for generating airfoil geometries, preparing CFD cases, and evaluating aerodynamic performance. The longer-term objective is to extend the workflow towards multidisciplinary design optimisation using surrogate modelling, structural analysis, and radar-cross-section (RCS) modelling.

> **Project status:** The current work is focused on the aerodynamic workflow: parametric airfoil generation, mesh preparation with Gmsh, and CFD analysis with OpenFOAM. Surrogate modelling, optimisation, structural analysis, and RCS analysis are planned extensions, not yet presented as completed capabilities.

## Motivation

Airfoil design involves balancing competing requirements. Aerodynamic performance is one part of the problem; structural behaviour and electromagnetic signature can also matter depending on the application.

This project is being developed as an automated framework that can progressively connect these analyses. The immediate goal is to establish a reliable and reproducible CFD workflow and generate a trustworthy dataset that can support later optimisation.

## Current workflow

The primary notebook, `notebooks/Main.ipynb`, is intended to document the main workflow:

1. **Geometry generation** – create four-digit NACA airfoil profiles using Python.
2. **Mesh generation** – prepare computational meshes with Gmsh.
3. **CFD case preparation** – generate OpenFOAM case files and configure the simulation.
4. **CFD execution** – run the incompressible-flow solver using OpenFOAM.
5. **Post-processing** – extract aerodynamic coefficients, including lift (`CL`), drag (`CD`), and pitching moment (`Cm`), alongside selected run diagnostics.
6. **Parametric studies** – configure airfoil and angle-of-attack cases for systematic evaluation.

The workflow is under active development. A configured sweep or a defined set of candidate geometries should not be interpreted as evidence that every case has already been run or validated.

## Repository structure

The repository is being organised around the following structure:

```text
automated-airfoil-multiphysics-optimisation/
├── notebooks/
│   ├── Main.ipynb
│   └── Development.ipynb
├── src/
├── config/
├── results/
├── docs/
├── .gitignore
└── README.md
```

- **Main.ipynb** – primary, organised project workflow.
- **Development.ipynb** – separate workspace for experiments, debugging, and testing. It may be kept out of the public release if it contains temporary outputs or machine-specific information.
- **src/** – reusable Python modules as the notebook workflow is stabilised.
- **config/** – simulation and study configuration.
- **results/** – selected, verified outputs and plots; large generated case directories and meshes should not be committed by default.
- **docs/** – workflow notes, technical decisions, and validation documentation.

Some directories may be added as the project develops.

## Tools and technologies

- Python
- Jupyter Notebook
- Gmsh
- OpenFOAM

Additional tools under consideration for future stages include SMT for surrogate modelling and CalculiX for structural analysis. The RCS modelling approach has not yet been selected.

## Planned development

- Stabilise and validate the automated CFD case-generation and execution workflow.
- Improve sweep management, result recording, and reproducibility.
- Build and verify a CFD dataset across airfoil geometries and operating conditions.
- Investigate surrogate modelling to reduce the number of expensive CFD evaluations required during design exploration.
- Develop an optimisation loop that validates promising surrogate predictions with physics-based simulations.
- Extend the framework to structural analysis and RCS modelling, then investigate multidisciplinary optimisation.

## Reproducibility

The project is being developed with Python and OpenFOAM in a Linux environment. Exact dependency versions, installation instructions, solver settings, and validated benchmark cases will be documented as the workflow is consolidated.

At this stage, the repository should be treated as an active engineering project rather than a packaged, one-command installation.

## Results and validation

Results will be added here only when the corresponding simulation setup, run status, and post-processing have been checked. Numerical results should be accompanied by their operating conditions and relevant mesh/solver information so that they can be interpreted in context.

## Author

Developed by [CFDandBeyond](https://github.com/CFDandBeyond).
