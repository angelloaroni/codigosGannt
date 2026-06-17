import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import csv

# ── Leer CSV ─────────────────────────────────────────────────────────────────
def leer_csv(path):
    iters, makespans = [], []
    with open(path) as f:
        for row in csv.DictReader(f):
            iters.append(int(row['Iteracion']))
            makespans.append(int(row['Makespan']))
    return iters, makespans

# ── Configuración visual ──────────────────────────────────────────────────────
COLOR_LINEA  = '#1a56db'
COLOR_INICIO = '#e3452f'
COLOR_MEJOR  = '#16a34a'
FONDO_PANEL  = '#f8fafc'

# ── Datos por instancia ───────────────────────────────────────────────────────
instancias = [
    {
        'csv':     'convergencia_Pequena_5x4.csv',
        'titulo':  'Instancia Pequeña (5 trabajos × 4 máquinas)',
        'archivo': 'instancia1_bas1.txt',
        'output':  'convergencia_pequena.png',
    },
    {
        'csv':     'convergencia_Mediana_10x6.csv',
        'titulo':  'Instancia Mediana (10 trabajos × 6 máquinas)',
        'archivo': 'instancia2_car5.txt',
        'output':  'convergencia_mediana.png',
    },
    {
        'csv':     'convergencia_Grande_20x5.csv',
        'titulo':  'Instancia Grande (20 trabajos × 5 máquinas)',
        'archivo': 'instancia3_reC01.txt',
        'output':  'convergencia_grande.png',
    },
]

# ── Generar una imagen por instancia ─────────────────────────────────────────
for inst in instancias:
    iters, ms = leer_csv(inst['csv'])

    fig, ax = plt.subplots(figsize=(10, 5), facecolor='white')

    # Fondo y grilla
    ax.set_facecolor(FONDO_PANEL)
    ax.grid(True, linestyle='--', alpha=0.5, color='#cbd5e1', zorder=0)
    for spine in ax.spines.values():
        spine.set_edgecolor('#94a3b8')
        spine.set_linewidth(0.8)

    # Curva escalonada
    ax.step(iters, ms, where='post',
            color=COLOR_LINEA, linewidth=1.8, zorder=3, label='Mejor makespan')

    # Punto rojo = valor inicial
    ax.scatter(iters[0], ms[0],
               color=COLOR_INICIO, s=60, zorder=5,
               label=f'Inicial: {ms[0]}')

    # Punto verde estrella = mejor valor
    best_ms   = min(ms)
    best_iter = next(i for i, v in zip(iters, ms) if v == best_ms)
    ax.scatter(best_iter, best_ms,
               color=COLOR_MEJOR, s=70, marker='*', zorder=5,
               label=f'Mejor: {best_ms} (iter {best_iter})')

    # Línea horizontal punteada en el mejor valor
    ax.axhline(y=best_ms, color=COLOR_MEJOR,
               linestyle=':', linewidth=1.0, alpha=0.7, zorder=2)

    # Títulos y etiquetas
    ax.set_title(
        f'Curva de Convergencia — {inst["titulo"]}\n'
        f'Fireworks Algorithm (PFSP) | Archivo: {inst["archivo"]}',
        fontsize=11, fontweight='bold', color='#1e293b', pad=10
    )
    ax.set_xlabel('Iteración', fontsize=10, color='#475569')
    ax.set_ylabel('Mejor Makespan', fontsize=10, color='#475569')
    ax.tick_params(labelsize=9, colors='#475569')

    # Leyenda
    leg = ax.legend(fontsize=9, loc='upper right',
                    framealpha=0.9, edgecolor='#cbd5e1', fancybox=False)
    leg.get_frame().set_linewidth(0.8)

    # Padding extra si la curva es plana
    ymin, ymax = ax.get_ylim()
    if (ymax - ymin) < 5:
        ax.set_ylim(ymin - 10, ymax + 10)

    plt.tight_layout()
    plt.savefig(inst['output'], dpi=180, bbox_inches='tight', facecolor='white')
    plt.close()
    print(f"Imagen guardada: {inst['output']}")
