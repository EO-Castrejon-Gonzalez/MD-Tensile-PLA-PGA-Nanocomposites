<!-- fullWidth: false tocVisible: false tableWrap: true -->
# README – Part II: Tensile Test Simulations

## Description

This repository contains the input files, scripts, and workflow required to perform the second stage of the project, focused on system preparation, thermal treatment, cooling, and tensile testing simulations.

All simulations were carried out using **LAMMPS (version 4 Jan 2019)** with the standard configuration obtained from the official LAMMPS repository.

---

## Requirements

### Simulation Software

- LAMMPS (version: 4 Jan 2019)

### Python Dependencies

The following Python packages are required for data analysis:

- pandas
- numpy
- matplotlib
- seaborn
- scipy
- openpyxl

Install them using:

```bash
pip install pandas numpy matplotlib seaborn scipy openpyxl
```

## Folder Structure

Within each system directory, the workflow is divided into five sequential steps:

- `Step0`
- `Step1`
- `Step2`
- `Step3`
- `Step4`

Each step must be executed in order.

## Workflow Description

### Step 0 – Initial System Dimensions

Files:

- input0.dat
- pairparameters.dat
- structure.dat

Run:

```bash
lmp < input0.dat
```

This step determines the system dimensions (x, y, z), which are required for the next stage.

---

### Step 1 – System Replication

Files:

- input1.dat
- pairparameters.dat
- structure.dat

Run:

```bash
lmp < input1.dat
```

This step:

- Replicates the system twice along the z-axis
- Generates the file: finaldata1.dat

> [!important]
> Important:
>
> - Copy finaldata1.dat to the `Step2` folder.
> - For reinforced systems, one CNT must be removed after replication.

---

### Step 2 – Heating Process

File:

- input2.dat

Run:

```
lmp < input2.dat
```

This step:

1. Heats the system to:

   500 K for PLA

   400 K for PGA
2. Generates: finaldata2.dat

> [!important]
> Important: 
>
> - Copy finaldata2.dat to the `Step3` folder.

---

### Step 3 – Cooling Simulations

File:

- `input3.dat`

This step:

- Replicates the system 3 times along x and y directions
- Performs cooling rate simulations (Cooling 1 / Cooling 2)

Special considerations:

- For pure polymers: standard cooling process
- For reinforced systems:
  - Remove unnecessary CNTs after replication
  - Keep only the CNT corresponding to its position (CNT-A, CNT-B, CNT-C)

Output:

- `finaldata3.dat`

> [!important]
> **Important:**
>
> - Copy `finaldata3.dat` to the `Step4` folder.

---

### Step 4 – Tensile Test and Analysis

Files:

- input4.dat
- Data_analysis.py
- Energies_evolution.py

Run simulation:

```bash
lmp < input4.dat
```

This step performs the tensile test and generates:

**Outputs**

- structurewu_complete.lammpstrj → simulation trajectory (visualization)
- results_tension_test_complete.txt → tensile test data

---

## Data Analysis

### `Data_analysis.py`

- Processes tensile data
- Generates results reported in **Table 2 of the manuscript**

### `Energies_evolution.py`

- Produces normalized energy curves
- Corresponds to **Figure 11 of the manuscript**

---

> [!tip]
> ### Important Notes:
>
> - All steps must be executed sequentially (Step0 → Step4)
> - Intermediate files must be copied manually between steps
> - Ensure all Python dependencies are installed before running analysis scripts