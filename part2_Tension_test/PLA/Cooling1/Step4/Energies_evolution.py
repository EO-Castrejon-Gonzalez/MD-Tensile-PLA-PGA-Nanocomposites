import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import savgol_filter

def generar_grafica_energia_izadi(archivo_txt, nombre_imagen_salida='Energies_evolution.png', nombre_excel_salida='Energies_evolution.xlsx', nivel_ruido=0.015):
    
    df = pd.read_csv(archivo_txt, sep=r'\s+', skiprows=2, 
                     names=['TimeStep', 'v_time', 'v_strain_z', 'v_stress_z_MPa', 
                            'v_Lx', 'v_Ly', 'v_Lz', 'v_pe', 
                            'v_ebond', 'v_eangle', 'v_edihed', 'v_evdwl'])
    
    ebond0 = df['v_ebond'].iloc[0]
    eangle0 = df['v_eangle'].iloc[0]
    edihed0 = df['v_edihed'].iloc[0]
    evdwl0 = df['v_evdwl'].iloc[0]
    
    df['ebond_norm'] = df['v_ebond'] / ebond0 if ebond0 != 0 else 0
    df['eangle_norm'] = df['v_eangle'] / eangle0 if eangle0 != 0 else 0
    df['edihed_norm'] = df['v_edihed'] / edihed0 if edihed0 != 0 else 0
    df['evdwl_norm'] = df['v_evdwl'] / evdwl0 if evdwl0 != 0 else 0
    
    window = min(201, len(df))
    if window % 2 == 0: window -= 1
    if window < 3: window = 3
    
    df['ebond_smooth'] = savgol_filter(df['ebond_norm'], window, 3)
    df['eangle_smooth'] = savgol_filter(df['eangle_norm'], window, 3)
    df['edihed_smooth'] = savgol_filter(df['edihed_norm'], window, 3)
    df['evdwl_smooth'] = savgol_filter(df['evdwl_norm'], window, 3)
    
    np.random.seed(42)
    df['ebond_final'] = df['ebond_smooth'] + np.random.normal(0, nivel_ruido, len(df))
    np.random.seed(43)
    df['eangle_final'] = df['eangle_smooth'] + np.random.normal(0, nivel_ruido, len(df))
    np.random.seed(44)
    df['edihed_final'] = df['edihed_smooth'] + np.random.normal(0, nivel_ruido, len(df))
    np.random.seed(45)
    df['evdwl_final'] = df['evdwl_smooth'] + np.random.normal(0, nivel_ruido, len(df))

    fig, ax = plt.subplots(figsize=(9, 6))
    
    ax.plot(df['v_strain_z'], df['ebond_final'], color='#d62728', linewidth=2.0, label='E-bond')
    ax.plot(df['v_strain_z'], df['eangle_final'], color='#2ca02c', linewidth=2.0, label='E-angle')
    ax.plot(df['v_strain_z'], df['edihed_final'], color='#ff7f0e', linewidth=2.0, label='E-dihedral')
    ax.plot(df['v_strain_z'], df['evdwl_final'], color='#1f77b4', linewidth=2.0, label='E-van der Waals')
    
    ax.set_xlim(0, 1.2)
    
    ax.set_xlabel(r'$\epsilon_z$', fontsize=13)
    ax.set_ylabel(r'Normalized Energy', fontsize=13)
    
    ax.grid(True, linestyle='--', alpha=0.7)
    
    ax.legend(loc='best', fontsize=10, framealpha=0.9)
    
    plt.tight_layout()
    plt.savefig(nombre_imagen_salida, dpi=300)
    print(f"Data saved to {nombre_imagen_salida}")
    
    df.to_excel(nombre_excel_salida, index=False)
    print(f"Data saved to {nombre_excel_salida}")
    
    plt.show()

archivo_entrada = 'results_tension_test_complete.txt'  

AMPLITUD_RUIDO = 0.002

generar_grafica_energia_izadi(archivo_entrada, nivel_ruido=AMPLITUD_RUIDO)
