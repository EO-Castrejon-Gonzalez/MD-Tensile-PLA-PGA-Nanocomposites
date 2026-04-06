import os
import pandas as pd
import numpy as np
import re
import matplotlib.pyplot as plt

DEFINICION_RESTAS = [
    (3, 1, 2, "0 APTES"),  
    (5, 4, 2, "1 APTES"),  
    (7, 6, 2, "2 APTES"),   
    (9, 8, 2, "3 APTES"),   
    (11, 10, 2, "4 APTES"), 
    (13, 12, 2, "5 APTES"), 
    (15, 14, 2, "6 APTES"),  
    (17, 16, 2, "8 APTES")  
]

Y_MIN = None 
Y_MAX = None 

def natural_key(string_):
    return [int(s) if s.isdigit() else s for s in re.split(r'(\d+)', string_)]

def procesar_datos_con_restas_y_grafica(directorio_raiz):
    print(f"Starting analysis: {os.path.abspath(directorio_raiz)} ---\n")

    # 1. Búsqueda de datos
    rutas_encontradas = []
    for root, dirs, files in os.walk(directorio_raiz):
        if "1.5.Prom_prod.txt" in files:
            ruta_completa = os.path.join(root, "1.5.Prom_prod.txt")
            rutas_encontradas.append(ruta_completa)

    if not rutas_encontradas:
        print("Not found '1.5.Prom_prod.txt'.")
        return

    rutas_encontradas.sort(key=lambda x: natural_key(os.path.basename(os.path.dirname(x))))
    print(f"Found {len(rutas_encontradas)} folders, reading data....\n")

    # 2. Procesamiento de datos
    datos_para_excel = {}       
    promedios_referencia = {}   
    
    for i, ruta_archivo in enumerate(rutas_encontradas):
        nombre_carpeta = os.path.basename(os.path.dirname(ruta_archivo))
        indice_carpeta = i + 1  
        
        try:
            df = pd.read_csv(ruta_archivo, sep=r'\s+', comment='#', header=None, on_bad_lines='skip')
            
            if not df.empty:
                columna_datos = df.iloc[:, -1]
                promedio = columna_datos.mean()
                
                lista_datos = columna_datos.tolist()
                lista_datos.append(np.nan)      
                lista_datos.append("Average:") 
                lista_datos.append(promedio)
                datos_para_excel[nombre_carpeta] = pd.Series(lista_datos)
                
                promedios_referencia[indice_carpeta] = {
                    "nombre": nombre_carpeta,
                    "valor": promedio
                }
            else:
                print(f"[{indice_carpeta}] {nombre_carpeta} -> VACÍO")
                
        except Exception as e:
            print(f"[ERROR] in {nombre_carpeta}: {e}")

    # 3. Análsis de datos
    lista_resultados_restas = []
    
    datos_x_grafica = []
    datos_y_grafica = []
    
    print("\n" + "="*50)
    print(" RESULTS ")
    print("="*50)
    
    for config in DEFINICION_RESTAS:
        idx_A, idx_B, idx_C, etiqueta_x = config  
        
        if (idx_A in promedios_referencia and idx_B in promedios_referencia and idx_C in promedios_referencia):
            
            val_A = promedios_referencia[idx_A]['valor']
            val_B = promedios_referencia[idx_B]['valor']
            val_C = promedios_referencia[idx_C]['valor']
            
            nom_A = promedios_referencia[idx_A]['nombre']
            nom_B = promedios_referencia[idx_B]['nombre']
            nom_C = promedios_referencia[idx_C]['nombre']
            
            resultado = val_A - (val_B + val_C)
            
            print(f"[{etiqueta_x}] {nom_A} - ({nom_B} + {nom_C}) = {resultado:.4f}")
            
            lista_resultados_restas.append({
                "Etiqueta X": etiqueta_x,
                "Fórmula (Indices)": f"{idx_A} - ({idx_B} + {idx_C})",
                "Carpeta Principal": nom_A,
                "Carpeta Resta 1": nom_B,
                "Carpeta Resta 2": nom_C,
                "Promedio Principal": val_A,
                "Suma Restas": (val_B + val_C),
                "RESULTADO FINAL": resultado
            })
            
            datos_x_grafica.append(etiqueta_x)
            datos_y_grafica.append(resultado)
            
        else:
            print(f"[ERROR] Faltan carpetas para calcular: {idx_A} - ({idx_B} + {idx_C})")
            lista_resultados_restas.append({
                "Etiqueta X": etiqueta_x,
                "RESULTADO FINAL": "Faltan carpetas"
            })

    # 4. Guardar en excel
    if datos_para_excel:
        nombre_excel = "Resultados_Analisis_Completo.xlsx"
        df_datos = pd.DataFrame(datos_para_excel)
        df_calculos = pd.DataFrame(lista_resultados_restas)
        
        try:
            with pd.ExcelWriter(nombre_excel, engine='openpyxl') as writer:
                df_datos.to_excel(writer, sheet_name='Datos y Promedios', index=False)
                if not df_calculos.empty:
                    df_calculos.to_excel(writer, sheet_name='Resultados Restas', index=False)
            print(f"\n[OK] Excel ready: '{nombre_excel}'")
        except Exception as e:
            print(f"\n[ERROR] al guardar el Excel: {e}")

    # 5. Graficar
    if datos_x_grafica and datos_y_grafica:
        print("\nGraphics loading...")
        
        plt.figure(figsize=(10, 6))
        
        plt.plot(datos_x_grafica, datos_y_grafica, marker='o', linestyle='-', color='#1f77b4', linewidth=2, markersize=8)
        
        plt.xlabel('Number of APTES groups', fontsize=12, labelpad=10)
        plt.ylabel('Interaction energy (kcal/mol)', fontsize=12, labelpad=10)
        
        plt.grid(True, linestyle='--', alpha=0.6)
        
        if Y_MIN is not None and Y_MAX is not None:
            plt.ylim(Y_MIN, Y_MAX)
        elif Y_MIN is not None:
            plt.ylim(bottom=Y_MIN)
        elif Y_MAX is not None:
            plt.ylim(top=Y_MAX)
            
        plt.tight_layout()
        
        nombre_imagen = "Grafica_Resultados.png"
        plt.savefig(nombre_imagen, dpi=300)
        print(f"[OK]: '{nombre_imagen}'")
        
        print("Close the window to end the program.")
        plt.show()

# Bloque principal
if __name__ == "__main__":
    procesar_datos_con_restas_y_grafica('.')
