<!-- fullWidth: false tocVisible: false tableWrap: true -->
# README

## Folder Structure

Within the `Interaction_energy` directory, you will find two subfolders and two Python scripts, as described below:

### Folders

- PLA
- PGA

### Python Scripts

- `Best_interaction.py`
- `Heat_map.py`

---

Inside each of these folders (`PLA` and `PGA`), there are five subfolders corresponding to different temperatures and one Python script:

### Temperature Folders

- 300K
- 350K
- 400K
- 450K
- 500K

### Python Script

- `Data_analysis.py`

---

Within each temperature folder, the systems used in this study are organized. These include:

- Individual structures of PLA and CNT
- Systems with varying numbers of APTES groups (from 0 to 8)
- Complete systems of PLA/CNT

In total, there are **17 folders** per temperature, along with a Python script named:

- `Average.py`

---

## Execution Instructions

Inside each of the 17 folders containing the system structures, you will find three files:

- `input.dat`
- `pairparameters.dat`
- `structure.dat`

### File Description

- `input.dat`: LAMMPS input script used to perform the simulation
- `pairparameters.dat`: Lennard-Jones parameters for the systems
- `structure.dat`: Contains bond, angle, dihedral coefficients, as well as atomic positions and charges

---

### Running Simulations

To execute the simulations, navigate into each folder and run:

```bash
lmp < input.dat
```

### Important

All simulations in every folder must be completed before running any Python analysis scripts.

## Description of Python Scripts

### `Average.py`

This script searches within each system folder for the file:

- `1.5.Prom_prod.txt`

This file contains production data from the simulations. The script:

1. Averages the data for each system
2. Computes interaction-related values using the corresponding equation (as described in the manuscript), where:
   - `n` = number of APTES groups
   - `polymer` = PLA or PGA

Finally, the script generates:

- `Grafica_Resultados.png`
- `Resultados_Analisis_Completo.xlsx`

---

### `Data_analysis.py`

This script must be executed **after running `Average.py`**.

This script:

- Reads the file `Resultados_Analisis_Completo.xlsx` from each temperature folder
- Compares results across temperatures

Outputs:

- `energia_vs_temperatura_con_SD.png`
- `Comparativa_Global_Restas.xlsx`

---

### `Best_interaction.py`

This script must be executed after completing the previous analysis in both `PLA` and `PGA` directories.

It:

- Reads `Comparativa_Global_Restas.xlsx`
- Identifies the system with the **best interaction (most negative value)**

Output:

- `values.png`

---

### `Heat_map.py`

This script generates heat maps for both PLA and PGA systems, showing:

- Optimal working regions
- Relationship between temperature and number of APTES groups

---

## Requirements

### Simulation Software

- LAMMPS (version: 4 Jan 2019).
- Standard configuration obtained from the official LAMMPS repository.

### Python Dependencies

- pandas
- numpy
- matplotlib
- seaborn
- scipy
- openpyxl

You can install them using:\

```
pip install pandas numpy matplotlib seaborn scipy openpyxl
```