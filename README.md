<!-- fullWidth: false tocVisible: false tableWrap: true -->
# Molecular Dynamics Simulations of PLA/PGA–CNT Nanocomposites

## Abstract

This repository provides all input files, simulation workflows, and analysis scripts required to reproduce the molecular dynamics simulations reported in the associated manuscript. The study focuses on the interaction behavior and mechanical properties of PLA/PGA–CNT nanocomposites, including the effect of APTES functionalization and temperature on system performance.

The repository is structured to ensure full transparency and reproducibility, in accordance with the data and code availability requirements of Computational Materials Science.

---

## Overview

The project is divided into two main parts:

- **Part I – Interaction Energy Analysis**\
  Evaluation of interaction energies between polymer matrices (PLA and PGA) and carbon nanotubes (CNTs) with varying levels of APTES functionalization.
- **Part II – Thermal Processing and Mechanical Testing**\
  Simulation of thermal treatment, cooling processes, and tensile testing to evaluate the mechanical response of the nanocomposite systems.

---

## Scientific Objectives

- Quantify interaction energies as a function of temperature and functionalization degree
- Analyze the influence of APTES groups on interfacial behavior
- Simulate thermal history effects (heating and cooling rates)
- Evaluate tensile properties and mechanical stability of nanocomposites

---

## Repository Structure

project/

├── part1_interaction_energy/ # Interaction energy simulations and analysis

├── part2_tensile_test/ # Thermal processing and tensile simulations

├── README.md

Each subdirectory contains detailed instructions, input files, and scripts necessary to reproduce the corresponding results.

---

##  Methods and Reproducibility 

 All simulations were performed using: 

-  LAMMPS (version 4 Jan 2019) with standard configuration   

 The repository includes: 

- Complete LAMMPS input files (`.dat`).   
- Force field parameters (Lennard-Jones).   
- Fully defined atomic structures.   
- Python scripts for post-processing and data analysis.   

 

All results reported in the manuscript can be reproduced by executing the workflows described in each section. 

---

 

## Software Requirements 

 

### Simulation Software 

LAMMPS (4 Jan 2019) 

 

### Python Dependencies 

- pandas   
- numpy   
- matplotlib   
- seaborn   
- scipy   
- openpyxl   

 

Installation: 

```bash
pip install pandas numpy matplotlib seaborn scipy openpyxl
```

---

## Workflow Summary

### Part I – Interaction Energy

- Temperature range: 300–500 K
- Systems: PLA/CNT and PGA/CNT with 0–8 APTES groups
- Outputs:
  - Interaction energy plots
  - Comparative datasets
  - Heat maps identifying optimal conditions

---

### Part II – Tensile Test Simulations

Sequential workflow:

1. System initialization
2. Structural replication
3. Thermal treatment (heating)
4. Cooling simulations
5. Tensile testing

Outputs:

- Stress–strain data
- Energy evolution curves
- Simulation trajectories
- Processed datasets used in the manuscript

---

## Data Availability

All data, input files, and analysis scripts that support the findings of this study are openly available in this repository.\
The repository includes all necessary files to reproduce the molecular dynamics simulations, interaction energy calculations, and tensile test analyses reported in the manuscript.

---