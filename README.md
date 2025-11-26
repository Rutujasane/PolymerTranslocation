# Polymer Translocation
<img width="600" height="300" alt="image" src="https://github.com/user-attachments/assets/d67ff6eb-6e61-4e49-bb13-4272923f881f" />

Image Ref: https://doi.org/10.1039/C4SM01819B
## Overview
This repository contains LAMMPS input script, data files, and analysis scripts for simulating polymer translocation through a nanopore under the influence of an electric field and crowding agents.

## Repository Structure
*   **`src`**: Main LAMMPS input script.
*   **`poly_*.data`**: Initial configurations for polymer chains of lengths $N = 20, 35, 50, 75, 100$.
*   **Analysis Scripts (`.py`)**:
    *   `velocity.py`: Plots translocation velocity vs timestep.
    *   `scaling-log.py`: Computes scaling laws using log-log plot.
    *   `pore-size.py`: Plots tail position at different timesteps.
*   **Directories**:
    *   `Movie/`, `Outputs/`, `Results/`: Storage for simulation trajectories, logs, and final data.
    *    `Movie/` visualised using OVITO software

## Requirements
*   **LAMMPS** (Molecular Dynamics Simulator)
*   **Python 3.x** (NumPy/Matplotlib for analysis)
*   **OVITO** For visualization

## Usage
To run the simulation:
```bash
mpirun -np 4 lmp -in ./src
