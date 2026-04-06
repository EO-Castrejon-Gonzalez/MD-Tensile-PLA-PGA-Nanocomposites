import pandas as pd
import matplotlib.pyplot as plt
import os
import glob

def procesar_y_graficar_automatico():
    patron = "**/Comparativa_Global_Restas.xlsx"
    archivos_encontrados = glob.glob(patron, recursive=True)

    if not archivos_encontrados:
        print("--- No se encontraron archivos 'Comparativa_Global_Restas.xlsx' ---")
        return

    resultados_optimos = [] 

    fig, ax = plt.subplots(figsize=(10, 6))


    for ruta in archivos_encontrados:
        try:
            nombre_carpeta = os.path.basename(os.path.dirname(ruta))
            df = pd.read_excel(ruta, sheet_name='Sheet1')
            
            cols_temp = [c for c in df.columns if c != 'Etiqueta X']
            avg_series = df.set_index('Etiqueta X')[cols_temp].mean(axis=1)
            
            optimo_valor = avg_series.min()
            optimo_etiqueta = avg_series.idxmin()
            
            resultados_optimos.append({
                'Carpeta': nombre_carpeta,
                'Configuracion': optimo_etiqueta,
                'Energia': optimo_valor
            })

            x_vals = avg_series.index.str.extract(r'(\d+)').astype(int)
            ax.plot(x_vals, avg_series.values, marker='o', label=nombre_carpeta, linewidth=2)
            
            x_opt = int(''.join(filter(str.isdigit, optimo_etiqueta)))
            ax.annotate(f'Min: {optimo_valor:.1f}', 
                        xy=(x_opt, optimo_valor), 
                        xytext=(x_opt, optimo_valor - 15),
                        arrowprops=dict(arrowstyle='->', lw=1.5),
                        ha='center', fontsize=9)

        except Exception as e:
            print(f"Error procesando {ruta}: {e}")

    ax.set_title('Average interaction energies', fontsize=13, fontweight='bold')
    ax.set_xlabel('Number of APTES groups', fontsize=11)
    ax.set_ylabel('Average energy (kcal/mol)', fontsize=11)
    ax.grid(True, linestyle=':', alpha=0.6)
    ax.legend(bbox_to_anchor=(1.05, 1), loc='upper left') 

    print("\n" + "="*50)
    print("Summary of results")
    print("="*50)
    for res in resultados_optimos:
        print(f"System: {res['Carpeta']}")
        print(f"  -> Best configuration: {res['Configuracion']}")
        print(f"  -> Minimum energy: {res['Energia']:.3f} kcal/mol")
        print("-" * 30)

    plt.tight_layout()
    plt.savefig('values.png', dpi=300, bbox_inches='tight')
    print("\nReady: values.png")
    plt.show()

if __name__ == "__main__":
    generar_mapas_por_carpeta = None
    procesar_y_graficar_automatico()
