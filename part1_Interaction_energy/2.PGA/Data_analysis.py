import os
import pandas as pd
import matplotlib.pyplot as plt
import re

def natural_key(string_):
    return [int(s) if s.isdigit() else s for s in re.split(r'(\d+)', string_)]

def compilar_y_graficar_resultados(directorio_raiz):
    print(f"Searching: {os.path.abspath(directorio_raiz)} ---\n")

    nombre_archivo_objetivo = "Resultados_Analisis_Completo.xlsx"
    hoja_objetivo = "Resultados Restas"
    
    datos_para_grafica = {}
    lista_dataframes_para_excel = []
    
    archivos_encontrados = 0

    # 1. Búsqueda de archivos
    for root, dirs, files in os.walk(directorio_raiz):
        dirs.sort(key=natural_key)
        
        if nombre_archivo_objetivo in files:
            ruta_completa = os.path.join(root, nombre_archivo_objetivo)
            nombre_carpeta = os.path.basename(root)
            
            try:
                df = pd.read_excel(ruta_completa, sheet_name=hoja_objetivo)
                
                if 'Etiqueta X' in df.columns and 'RESULTADO FINAL' in df.columns:
                    
                    df['RESULTADO FINAL'] = pd.to_numeric(df['RESULTADO FINAL'], errors='coerce')
                    
                    df_limpio = df.dropna(subset=['RESULTADO FINAL'])
                    
                    if not df_limpio.empty:
                        x_vals = df_limpio['Etiqueta X'].tolist()
                        y_vals = df_limpio['RESULTADO FINAL'].tolist()
                        
                        datos_para_grafica[nombre_carpeta] = {'x': x_vals, 'y': y_vals}
                        
                        df_temp = df_limpio[['Etiqueta X', 'RESULTADO FINAL']].copy()
                        df_temp.rename(columns={'RESULTADO FINAL': nombre_carpeta}, inplace=True)
                        lista_dataframes_para_excel.append(df_temp)
                        
                        print(f"[OK] reading: {nombre_carpeta}")
                        archivos_encontrados += 1
                    else:
                        print(f"[AVISO] '{nombre_carpeta}' no tiene datos numéricos válidos en 'RESULTADO FINAL'.")
                else:
                    print(f"[ERROR] Faltan las columnas 'Etiqueta X' o 'RESULTADO FINAL' en {nombre_carpeta}")
                    
            except ValueError:
                print(f"[AVISO] Saltando '{nombre_carpeta}': No se encontró la hoja '{hoja_objetivo}'.")
            except Exception as e:
                print(f"[ERROR] No se pudo procesar '{nombre_carpeta}': {e}")

    if archivos_encontrados == 0:
        print("\nNo se encontraron archivos válidos para procesar.")
        return

    # 2. Creación del EXCEL
    print("\nData analysis...")
    df_global = lista_dataframes_para_excel[0]
    for df_temp in lista_dataframes_para_excel[1:]:
        df_global = pd.merge(df_global, df_temp, on='Etiqueta X', how='outer')
        
    nombre_excel_salida = "Comparativa_Global_Restas.xlsx"
    try:
        df_global.to_excel(nombre_excel_salida, index=False)
        print(f"[OK] Excel created: '{nombre_excel_salida}'")
    except Exception as e:
        print(f"[ERROR] Al guardar el Excel (¿está abierto?): {e}")

if __name__ == "__main__":
    # '.' significa que buscará en la carpeta actual y en todas sus subcarpetas
    compilar_y_graficar_resultados('.')

# 3. Lectura del archivo Excel
archivo_excel = 'Comparativa_Global_Restas.xlsx'

try:
    df = pd.read_excel(archivo_excel)
    columnas_temp = ['300K', '350K', '400K', '450K', '500K']
    valores_x_temp = [300, 350, 400, 450, 500]


    df['SD'] = df[columnas_temp].std(axis=1)

    plt.figure(figsize=(12, 7))

    for index, fila in df.iterrows():
        etiqueta = fila['Etiqueta X']
        sd_valor = fila['SD']
        energias = fila[columnas_temp].values
        label_con_sd = f"{etiqueta} (d_e = {sd_valor:.2f})"
        
        plt.plot(valores_x_temp, energias, marker='s', linewidth=2, label=label_con_sd)

    # 4. Graficar
    plt.xlabel('Temperature (K)', fontsize=12)
    plt.ylabel('Interaction energy (kcal/mol)', fontsize=12)
    
    plt.legend(title="APTES/standard_deviation", bbox_to_anchor=(1.05, 1), loc='upper left')
    
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.tight_layout()

    plt.savefig('energia_vs_temperatura_con_SD.png', dpi=300)
    plt.show()

    print(f"Graphics complete.")

except FileNotFoundError:
    print(f"Error: No se encontró el archivo '{archivo_excel}'.")
except Exception as e:
    print(f"Ocurrió un error: {e}")
