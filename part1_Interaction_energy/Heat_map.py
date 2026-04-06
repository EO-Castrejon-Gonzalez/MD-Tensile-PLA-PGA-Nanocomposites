import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import glob

def generar_mapas_por_carpeta():
    patron = "**/Comparativa_Global_Restas.xlsx"
    archivos_encontrados = glob.glob(patron, recursive=True)

    if not archivos_encontrados:
        print("--- No se encontraron archivos 'Comparativa_Global_Restas.xlsx' ---")
        return

    print(f"--- Se encontraron {len(archivos_encontrados)} archivos. Procesando... ---")

    for ruta_completa in archivos_encontrados:
        try:
            nombre_carpeta = os.path.basename(os.path.dirname(ruta_completa))
            print(f"Procesando: {nombre_carpeta}")

            df = pd.read_excel(ruta_completa, sheet_name='Sheet1')

            df['APTES_num'] = df['Etiqueta X'].str.extract(r'(\d+)').astype(int)
            df.set_index('APTES_num', inplace=True)
            
            columnas_datos = [c for c in df.columns if c != 'Etiqueta X']
            df_plot = df[columnas_datos]

            plt.figure(figsize=(10, 8))
            
            sns.heatmap(df_plot, annot=True, fmt=".1f", cmap="YlGnBu_r", 
                        cbar_kws={'label': 'Interaction energy (kcal/mol)'})

            plt.title(f'Heat map: {nombre_carpeta}', fontsize=14, fontweight='bold')
            plt.ylabel('Number of APTES groups', fontsize=12)
            plt.xlabel('Temperature (K)', fontsize=12)

            nombre_salida = f"heatmap_{nombre_carpeta}.png"
            plt.tight_layout()
            plt.savefig(nombre_salida, dpi=300)
            plt.close() 
            
            print(f"Hecho: {nombre_salida}")

        except Exception as e:
            print(f"Error en {ruta_completa}: {e}")

if __name__ == "__main__":
    generar_mapas_por_carpeta()
