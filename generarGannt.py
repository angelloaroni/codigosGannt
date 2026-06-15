import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from datetime import date, timedelta

FECHA_INICIO = date(2026, 6, 3)
CSV_PATH     = "salida_codigo.csv"   
OUTPUT_PATH  = "gantt_pfsp.png"

JOB_ORDER  = ["J5", "J2", "J1", "J4", "J3"]
MACH_ORDER = ["M1", "M2", "M3", "M4"]
JOB_COLORS = {
    "J5": "#4472C4",   
    "J2": "#ED7D31",   
    "J1": "#70AD47",   
    "J4": "#FFC000",   
    "J3": "#FF5050",   
}

gantt_raw = {}
with open(CSV_PATH) as f:
    for row in csv.DictReader(f):
        gantt_raw[(row["trabajo"], row["maquina"])] = (
            int(row["inicio"]),
            int(row["fin"]),
            int(row["duracion"])
        )

# ============================================================
# Generar el gráfico
# ============================================================
fig, ax = plt.subplots(figsize=(14, 5))
fig.patch.set_facecolor("white")

BAR_HEIGHT = 0.55
# Invertir orden para que M1 quede arriba en el gráfico
mach_y = {m: i for i, m in enumerate(reversed(MACH_ORDER))}

for mach in MACH_ORDER:
    y = mach_y[mach]
    for job in JOB_ORDER:
        ini, fin, dur = gantt_raw[(job, mach)]
        ax.barh(y, dur, left=ini, height=BAR_HEIGHT,
                color=JOB_COLORS[job], edgecolor="white", linewidth=0.8)
        # Etiqueta del trabajo dentro de la barra si hay espacio
        if dur >= 4:
            ax.text(ini + dur / 2, y, job,
                    ha="center", va="center",
                    fontsize=8, fontweight="bold", color="white")

# ── Eje Y: máquinas ──
ax.set_yticks(list(mach_y.values()))
ax.set_yticklabels(list(mach_y.keys()), fontsize=11)

# ── Eje X: unidades de tiempo + fechas ──
makespan = 52
dias_ticks  = list(range(0, makespan + 1, 5))
fecha_ticks = [FECHA_INICIO + timedelta(days=d) for d in dias_ticks]
ax.set_xticks(dias_ticks)
ax.set_xticklabels(
    [f.strftime("%d/%m/%Y") for f in fecha_ticks],
    rotation=35, ha="right", fontsize=8
)
ax.set_xlim(0, makespan + 1)

# ── Línea de makespan ──
ax.axvline(x=makespan, color="red", linestyle="--", linewidth=1.2)

# ── Grid ──
ax.set_axisbelow(True)
ax.xaxis.grid(True, linestyle="--", alpha=0.4, color="gray")
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# ── Título y etiquetas ──
ax.set_title(
    "Diagrama de Gantt — Instancia Pequeña (5×4)\n"
    "Secuencia: [J5, J2, J1, J4, J3]  |  Makespan: 52 días  |  Inicio: 03/06/2026",
    fontsize=11, fontweight="bold", pad=12
)
ax.set_xlabel("Tiempo (días desde 03/06/2026)", fontsize=10)
ax.set_ylabel("Máquina", fontsize=10)



plt.tight_layout()
plt.savefig(OUTPUT_PATH, dpi=150, bbox_inches="tight", facecolor="white")
print(f"Imagen guardada en: {OUTPUT_PATH}")