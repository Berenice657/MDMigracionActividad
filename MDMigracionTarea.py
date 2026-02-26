# ==========================================================
# TRABAJO PRÁCTICO: MODELOS DE MIGRACIÓN - MICHOACÁN 2024
# ==========================================================

import pandas as pd

# =========================
# DATOS INICIALES
# =========================

P_2024 = 4748000
inmigrantes = 85000
emigrantes = 195000
nacimientos = 65000
defunciones = 38000

# ==========================================================
# TAREA 1: ECUACIÓN DE BALANCE Y TASAS
# ==========================================================

MN = inmigrantes - emigrantes
CN = nacimientos - defunciones
CT = CN + MN
P_2025 = P_2024 + CT
Pm = (P_2024 + P_2025) / 2

TMN = (MN / Pm) * 1000
TI = (inmigrantes / Pm) * 1000
TE = (emigrantes / Pm) * 1000

tabla_tarea1 = pd.DataFrame({
    "Indicador": [
        "Migración Neta",
        "Crecimiento Natural",
        "Crecimiento Total",
        "Población 2025",
        "TMN (por mil)",
        "TI (por mil)",
        "TE (por mil)"
    ],
    "Valor": [
        MN,
        CN,
        CT,
        P_2025,
        round(TMN,2),
        round(TI,2),
        round(TE,2)
    ]
})

print("\n===== TAREA 1 =====")
print(tabla_tarea1)

# ==========================================================
# TAREA 2: IMPACTO RELATIVO
# ==========================================================

TCN = (CN / Pm) * 1000
TCT = (CT / Pm) * 1000
Impacto_Relativo = (TMN / TCN) * 100

tabla_tarea2 = pd.DataFrame({
    "Indicador": ["TCN (por mil)", "TMN (por mil)", "TCT (por mil)", "Impacto Relativo (%)"],
    "Michoacán": [round(TCN,2), round(TMN,2), round(TCT,2), round(Impacto_Relativo,2)],
    "México": [7.25, -2.27, 4.98, -31.3]
})

veces_mayor = abs(Impacto_Relativo) / 31.3

print("\n===== TAREA 2 =====")
print(tabla_tarea2)
print("\nEl impacto de migración en Michoacán es",
      round(veces_mayor,1),
      "veces mayor que en México.")

# ==========================================================
# TAREA 3: PROYECCIONES 2024–2029
# ==========================================================

years = 5
poblaciones = [P_2024]

for i in range(years):
    poblaciones.append(poblaciones[-1] + CT)

tabla_proyeccion = pd.DataFrame({
    "Año": range(2024, 2030),
    "Población": poblaciones
})

perdida_5_anios = P_2024 - poblaciones[-1]

print("\n===== TAREA 3: PROYECCIÓN =====")
print(tabla_proyeccion)
print("\nPérdida total en 5 años:", perdida_5_anios)

# ==========================================================
# REMESAS
# ==========================================================

remesas_anuales = emigrantes * 300 * 20 * 12
remesas_percapita = remesas_anuales / P_2024
remesas_familia_mes = (remesas_percapita * 4) / 12

tabla_remesas = pd.DataFrame({
    "Indicador": [
        "Remesas anuales (pesos)",
        "Remesas per capita/año",
        "Remesas por familia/mes"
    ],
    "Valor": [
        remesas_anuales,
        round(remesas_percapita,2),
        round(remesas_familia_mes,2)
    ]
})

print("\n===== REMESAS =====")
print(tabla_remesas)

# ==========================================================
# ESCENARIO ALTERNATIVO (-50% EMIGRACIÓN)
# ==========================================================

emigrantes_esc = emigrantes * 0.5
MN_esc = inmigrantes - emigrantes_esc
CT_esc = CN + MN_esc

poblacion_esc = P_2024
for i in range(years):
    poblacion_esc += CT_esc

print("\n===== ESCENARIO -50% EMIGRACIÓN =====")
print("Población 2029 escenario base:", poblaciones[-1])
print("Población 2029 con -50% emigración:", int(poblacion_esc))
print("Diferencia:", int(poblacion_esc - poblaciones[-1]))