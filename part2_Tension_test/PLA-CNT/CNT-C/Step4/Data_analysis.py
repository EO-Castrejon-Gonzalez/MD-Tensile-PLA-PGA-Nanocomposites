import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import savgol_filter, find_peaks

def analizar_ensayo_tension(archivo_txt, archivo_salida_xlsx, nivel_ruido=2.0, crack_idx_manual=None):
    
    df = pd.read_csv(archivo_txt, sep=r'\s+', skiprows=2, 
                     names=['TimeStep', 'v_time', 'v_strain_z', 'v_stress_z_MPa', 
                            'v_Lx', 'v_Ly', 'v_Lz', 'v_pe', 
                            'v_ebond', 'v_eangle', 'v_edihed', 'v_evdwl'])
    
    Lx0, Ly0, Lz0 = df['v_Lx'].iloc[0], df['v_Ly'].iloc[0], df['v_Lz'].iloc[0]
    pe0 = df['v_pe'].iloc[0]
    
    df['strain_x'] = (df['v_Lx'] - Lx0) / Lx0
    df['strain_y'] = (df['v_Ly'] - Ly0) / Ly0
    df['volumen_A3'] = df['v_Lx'] * df['v_Ly'] * df['v_Lz']
    
    FACTOR_CONVERSION_MPA = 6947.7
    df['energy_density_MPa'] = ((df['v_pe'] - pe0) / df['volumen_A3']) * FACTOR_CONVERSION_MPA
    
    axial_strain = df['v_strain_z'].replace(0, np.nan)
    promedio_strain_xy = (df['strain_x'] + df['strain_y']) / 2
    df['poisson_ratio'] = -(promedio_strain_xy / axial_strain)
    
    window = min(201, len(df))
    if window % 2 == 0: window -= 1
    if window < 3: window = 3
    df['stress_smooth'] = savgol_filter(df['v_stress_z_MPa'], window, 4)
    
    np.random.seed(42) 
    ruido_gaussiano = np.random.normal(0, nivel_ruido, len(df))
    df['stress_smooth_ruido'] = df['stress_smooth'] + ruido_gaussiano
    
    initial_point = 0.0005
    final_point = 0.020
    FP_real = final_point * 100
    
    mask_elastico = (df['v_strain_z'] >= initial_point) & (df['v_strain_z'] <= final_point)
    df_elast = df[mask_elastico]
    
    E_GPa = np.nan
    poisson = np.nan
    esfuerzo_final_elastico = np.nan
    esfuerzo_final_elastico_smooth = np.nan
    x_line, y_line = [], []
    
    if len(df_elast) > 1:
        pendiente, intercepto = np.polyfit(df_elast['v_strain_z'], df_elast['stress_smooth_ruido'], 1)
        
        E_GPa = pendiente / 1000
        poisson = df_elast['poisson_ratio'].mean()
        
        esfuerzo_final_elastico = df_elast['stress_smooth_ruido'].iloc[-1]
        esfuerzo_final_elastico_smooth = df_elast['stress_smooth'].iloc[-1]
        
        x_line = np.array([0, final_point]) 
        y_line = pendiente * x_line + intercepto
        
    peaks, _ = find_peaks(df['stress_smooth'], prominence=5, distance=50)
    if len(peaks) > 0:
        yield_idx = peaks[0]
    else:
        yield_idx = df[df['v_strain_z'] <= 0.2]['stress_smooth'].idxmax()
        
    yield_stress = df['stress_smooth'].iloc[yield_idx]
    yield_strain = df['v_strain_z'].iloc[yield_idx]
    resilience = df['energy_density_MPa'].iloc[yield_idx]
    
    if crack_idx_manual is not None and 0 <= crack_idx_manual < len(df):
        crack_idx = crack_idx_manual
    else:
        crack_idx = len(df) - 1
        
    fracture_strain = df['v_strain_z'].iloc[crack_idx]
    fracture_stress = df['stress_smooth_ruido'].iloc[crack_idx]
    toughness = df['energy_density_MPa'].iloc[crack_idx]
    
    df.to_excel(archivo_salida_xlsx, index=False)
    
    print("="*45)
    print("                RESULTS")
    print("="*45)
    print(f"Young's Modulus: {E_GPa:.4f} GPa")
    print(f"Linear Elastic Regime: {FP_real:.4f} %")
    print(f"Poisson ratio: {poisson:.4f}")
    print(f"Proportional stress: {esfuerzo_final_elastico:.4f} MPa")
    print(f"Yield stress : {yield_stress:.4f} MPa")
    print(f"Yield strain: {yield_strain*100:.4f} %")
    print(f"Resilience: {resilience:.4f} MPa")
    print(f"Toughness: {toughness:.4f} MPa")
    print("="*45)

    fig, ax = plt.subplots(figsize=(9, 6))
    
    ax.plot(df['v_strain_z'], df['stress_smooth_ruido'], color='#1f77b4', linewidth=2.0)
    
    if not np.isnan(E_GPa):
        ax.plot(x_line, y_line, color='red', linestyle='--', linewidth=2)
        ax.plot(final_point, esfuerzo_final_elastico_smooth, 'ms', markersize=6)
        
    ax.plot(yield_strain, yield_stress, 'ro', markersize=8, markeredgecolor='black')
    
    ax.plot(fracture_strain, fracture_stress, 'kx', markersize=10, markeredgewidth=2)
    
    ax.set_xlim(0, 1.5) 
    ax.set_ylim(0, 250)
    ax.set_xlabel(r'$\epsilon_z$', fontsize=12)
    ax.set_ylabel(r'$\sigma_z$ (MPa)', fontsize=12)
    ax.set_title('Tension test. Curve of stress-strain', fontsize=14, fontweight='bold')
    
    ax.grid(True, linestyle='--', alpha=0.7)
    
    plt.tight_layout()
    nombre_img = 'Tension_test.png'
    plt.savefig(nombre_img, dpi=300)
    
    plt.show()

# --- Configuración y Ejecución ---
archivo_entrada = 'results_tension_test_completeA.txt'
archivo_salida = 'results_tension_test_analized.xlsx'

AMPLITUD_RUIDO = 2.0  
INDICE_FRACTURA = 900

analizar_ensayo_tension(archivo_entrada, archivo_salida, nivel_ruido=AMPLITUD_RUIDO, crack_idx_manual=INDICE_FRACTURA)
