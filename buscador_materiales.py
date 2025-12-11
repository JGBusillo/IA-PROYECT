import pandas as pd
import numpy as np
import os

def cargar_datos(nombre_archivo):
    """Carga el archivo CSV en un DataFrame de pandas."""
    print(f"Cargando el archivo: {nombre_archivo}...")
    try:
        # **CORRECCIÓN CLAVE:** # Se añade encoding="latin-1" para soportar caracteres en español (ñ, acentos).
        df = pd.read_csv(nombre_archivo, encoding="latin-1")
        return df
    except FileNotFoundError:
        print(f"\n❌ ERROR: El archivo '{nombre_archivo}' no se encontró en el directorio actual.")
        return None
    except Exception as e:
        # Esto atrapará otros posibles errores de carga
        print(f"\n❌ ERROR al cargar el archivo: {e}")
        return None

def encontrar_valor_mas_cercano(df, columna_busqueda, valor_referencia):
    """Encuentra la fila con el valor más cercano al de referencia en la columna elegida."""
    # Convertir la columna a tipo numérico, forzando errores (como celdas vacías) a NaN
    columna_numerica = pd.to_numeric(df[columna_busqueda], errors='coerce')
    
    # Crear una copia del DataFrame que solo contenga filas con valores numéricos válidos en la columna de búsqueda.
    df_filtrado = df[columna_numerica.notna()].copy()
    columna_filtrada = columna_numerica[columna_numerica.notna()]

    if columna_filtrada.empty:
        return None, f"La columna '{columna_busqueda}' no contiene datos numéricos válidos para la búsqueda."

    # 1. Calcular la diferencia absoluta entre el valor de referencia y todos los valores en la columna
    diferencias = np.abs(columna_filtrada - valor_referencia)

    # 2. Encontrar el índice de la diferencia mínima (el valor más cercano)
    indice_mas_cercano = diferencias.idxmin()

    # 3. Obtener todos los datos de esa fila
    material_cercano = df_filtrado.loc[indice_mas_cercano]
    
    # 4. Obtener el valor exacto encontrado para referencia
    valor_encontrado = columna_filtrada.loc[indice_mas_cercano]
    
    return material_cercano, valor_encontrado

def main():
    # Nombre del archivo de datos
    nombre_archivo = "Hoja 1.csv" 
    
    df = cargar_datos(nombre_archivo)
    if df is None:
        return

    # Columnas numéricas disponibles para la búsqueda de cercanía (propiedades)
    columnas_disponibles = [
        'Precio [USD/kg]', 
        'Densidad [kg/m^3]', 
        'Modulo de Young [GPa]', 
        'Esfuerzo de Fluencia [MPa]', 
        'Esfuerzo Último [MPa]', 
        'Elongación [%]', 
        'Dureza [Vickers]', 
        'Tenacidad a la fractura [MPa m^1/2]', 
        'Temperatura de fusión [K]'
    ]

    print("\n--- Buscador de Materiales ---\n")

    while True:
        print("Columnas de búsqueda disponibles (propiedades numéricas):")
        for i, col in enumerate(columnas_disponibles):
            print(f"  {i+1}. {col}")
        print("  0. Salir")

        # --- Selección de Columna ---
        seleccion_str = input("👉 Ingrese el número de la opción de búsqueda: ")
        if seleccion_str == '0':
            print("\n👋 ¡Gracias por usar el buscador! Hasta pronto.")
            break
        
        try:
            indice_columna = int(seleccion_str) - 1
            if 0 <= indice_columna < len(columnas_disponibles):
                columna_busqueda = columnas_disponibles[indice_columna]
            else:
                print("⚠️ Opción no válida. Por favor, ingrese un número de la lista.")
                continue
        except ValueError:
            print("⚠️ Entrada inválida. Por favor, ingrese un número.")
            continue
            
        # --- Ingreso del Valor de Referencia ---
        try:
            valor_referencia = float(input(f"\n➡️ Ingrese el valor deseado para '{columna_busqueda}': "))
        except ValueError:
            print("⚠️ Entrada inválida. Por favor, ingrese un número decimal o entero para el valor.")
            continue

        # --- Realizar Búsqueda ---
        material, valor_encontrado = encontrar_valor_mas_cercano(df, columna_busqueda, valor_referencia)

        if material is None:
            print(f"\n❌ Búsqueda fallida: {valor_encontrado}")
        else:
            print("\n--- 🔍 Resultado de la Búsqueda ---")
            print(f"Criterio: **{columna_busqueda}**")
            print(f"Valor de referencia: **{valor_referencia}**")
            print(f"Material Encontrado: **{material['Nombre']}**")
            print(f"Valor en el material encontrado: **{valor_encontrado}**")
            print(f"Diferencia absoluta: **{abs(valor_referencia - valor_encontrado):.4f}**")
            print("\n--- Ficha Completa del Material Más Cercano ---")
            
            # Imprimir todos los datos del material encontrado
            for clave, valor in material.items():
                print(f"**{clave}:** {valor}")
                
        print("\n" + "="*50 + "\n")

if __name__ == "__main__":
    df = None 
    main()
