
import pandas as pd
archivo = "datos_meteorologicos_colombia.csv"
dg = pd.read_csv (archivo)

departamentos_unicos = dg["departamento"].unique()

departamentos = {i+1: depto for i, depto in enumerate (departamentos_unicos)}

#print("=== DEPARTAMENTOS ===\n")


#for num, nombre in departamentos.items():
#    print(f"{num}. {nombre}")

Opcion_dep = int(input("\nIngresa el numero con respecto al departamento deseado: "))

if Opcion_dep in departamentos:
    depto = departamentos[Opcion_dep]
    # Filtrar temperaturas del departamento
    temperatura = dg[dg["departamento"] == depto]["temperatura"].tolist()
    viento = dg[dg["departamento"] == depto]["velocidad_viento_m_s"].tolist()
    Radiacion_solar = dg[dg["departamento"] == depto]["radiacion_solar_kw_m2"].tolist()
    # Temperatura
    max_temp = max(temperatura) if temperatura else None
    min_temp = min(temperatura) if temperatura else None
    # Velocidad del viento
    max_viento = max(viento) if viento else None
    min_viento = min(viento) if viento else None
    # Radiacion solar
    max_radiacion = max(Radiacion_solar) if Radiacion_solar else None 
    min_radiacion = min(Radiacion_solar) if Radiacion_solar else None

    #promedios
    prom_temp = sum(temperatura) / len(temperatura) if temperatura else None
    prom_viento = sum(viento) / len(viento) if viento else None
    prom_radiacion = sum(Radiacion_solar) / len(Radiacion_solar) if Radiacion_solar else None


    print(f"\n🌡️ Datos de Temperatura registradas en {depto}: {temperatura} \nMaximo:", max_temp,"°C" "\nMinimo:", min_temp,"°C" "\nPromedio:", prom_temp,"°C")
    print("")
    print(f" 💨 Datos de Velocidad del viento registrados en {depto}: {viento}\nMaximo:", max_viento,"Km/h \nMinimo:", min_viento,"Km/h"  "\nPromedio:", prom_viento,"Km/h")
    print("")
    print(f"☀️ Datos de Radiacion solar registrada en {depto}: {Radiacion_solar} \nMaximo:", max_radiacion,"kW/m2 \nMinimo:", min_radiacion,"kW/m2" "\nPromedio:", prom_radiacion,"kW/m2")
    print("")   
    
    
else:
    print("❌ Opción inválida. Intente nuevamente.")
    
# determinacion de maximos y minimos


