"""
KAELION PAPER 3: Figuras Teóricas
=================================
Autor: Erick Francisco Pérez Eugenio
Fecha: 28 Enero 2026

Genera las 4 figuras principales del Paper 3 desde fórmulas analíticas.
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch
from matplotlib.colors import LinearSegmentedColormap

# Configuración general
plt.rcParams['font.size'] = 12
plt.rcParams['axes.labelsize'] = 14
plt.rcParams['axes.titlesize'] = 14
plt.rcParams['figure.dpi'] = 150

# ============================================================
# CONSTANTES DERIVADAS (de Papers 1-2)
# ============================================================

V0 = np.sqrt(3)           # = 1.7321
phi0 = 1/np.sqrt(3)       # = 0.5774
w = 1/np.sqrt(2*V0)       # = 0.537 l_P
m_lambda = (12)**(1/4)    # = 1.8612
sigma = np.sqrt(2*V0)/6   # = 0.310 l_P^-3
rho_max = np.sqrt(3)/8    # = 0.217 l_P^-4

print("=" * 50)
print("KAELION PAPER 3: Generando Figuras")
print("=" * 50)
print(f"Constantes:")
print(f"  V₀ = {V0:.4f}")
print(f"  φ₀ = {phi0:.4f}")
print(f"  w = {w:.4f} ℓ_P")
print(f"  σ = {sigma:.4f} ℓ_P⁻³")
print(f"  ρ_max = {rho_max:.4f} ℓ_P⁻⁴")

# ============================================================
# FUNCIONES
# ============================================================

def lambda_kink(x, x0=0):
    """Perfil kink: λ(x) = 1/(1 + e^{-(x-x0)/w})"""
    return 1 / (1 + np.exp(-(x - x0) / w))

def V_lambda(lam):
    """Potencial: V(λ) = √3 λ²(1-λ)²"""
    return V0 * lam**2 * (1 - lam)**2

def rho_kink(x):
    """Densidad de energía: ρ(x) = (√3/8) sech⁴(x/2w)"""
    return (np.sqrt(3)/8) / np.cosh(x / (2*w))**4

def alpha_lambda(lam):
    """Corrección logarítmica: α(λ) = -1/2 - λ"""
    return -0.5 - lam

def lambda_radial(r, r_h=1):
    """Perfil radial BH: λ(r) = exp(-(r-r_h)/w)"""
    return np.exp(-(r - r_h) / w) * (r >= r_h) + 1.0 * (r < r_h)

# ============================================================
# FIGURA 1: Perfil Kink λ(x)
# ============================================================

print("\nGenerando Figura 1: Perfil Kink...")

fig1, ax1 = plt.subplots(figsize=(10, 6))

x = np.linspace(-5*w, 5*w, 500)
lam = lambda_kink(x)

ax1.plot(x/w, lam, 'b-', linewidth=2.5, label=r'$\lambda(x) = \frac{1}{1 + e^{-x/w}}$')
ax1.axhline(y=0.5, color='gray', linestyle='--', alpha=0.7, label=r'$\lambda = 0.5$ (transición)')
ax1.axhline(y=0.05, color='green', linestyle=':', alpha=0.7)
ax1.axhline(y=0.95, color='red', linestyle=':', alpha=0.7)

# Marcar región de transición
ax1.axvspan(-3, 3, alpha=0.1, color='orange', label=r'Región transición ($\Delta x \approx 6w$)')

# Anotaciones
ax1.annotate(r'Fase LQG ($\lambda \to 0$)', xy=(-4, 0.1), fontsize=11,
             bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.8))
ax1.annotate(r'Fase Holográfica ($\lambda \to 1$)', xy=(2, 0.85), fontsize=11,
             bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.8))

ax1.set_xlabel(r'$x/w$ (unidades de anchura)', fontsize=14)
ax1.set_ylabel(r'$\lambda(x)$', fontsize=14)
ax1.set_title(r'Paper 3, Fig. 1: Solución Kink (Pared de Dominio)', fontsize=14)
ax1.legend(loc='center right', fontsize=10)
ax1.set_xlim([-5, 5])
ax1.set_ylim([0, 1])
ax1.grid(True, alpha=0.3)

# Texto con valor de w
ax1.text(0.02, 0.98, f'$w = {w:.3f}\\,\\ell_P$\n$\\Delta x \\approx 3.2\\,\\ell_P$', 
         transform=ax1.transAxes, fontsize=11, verticalalignment='top',
         bbox=dict(boxstyle='round', facecolor='white', alpha=0.9))

fig1.tight_layout()
fig1.savefig('paper3_fig1_kink_profile.png', dpi=150, bbox_inches='tight')
print("  ✓ Guardada: paper3_fig1_kink_profile.png")

# ============================================================
# FIGURA 2: Densidad de Energía ρ(x)
# ============================================================

print("Generando Figura 2: Densidad de Energía...")

fig2, (ax2a, ax2b) = plt.subplots(1, 2, figsize=(14, 5))

# Panel izquierdo: ρ(x)
x = np.linspace(-5*w, 5*w, 500)
rho = rho_kink(x)

ax2a.fill_between(x/w, rho, alpha=0.3, color='red')
ax2a.plot(x/w, rho, 'r-', linewidth=2.5, label=r'$\rho(x) = \frac{\sqrt{3}}{8}\,\mathrm{sech}^4\left(\frac{x}{2w}\right)$')
ax2a.axhline(y=rho_max, color='darkred', linestyle='--', alpha=0.7, label=f'$\\rho_{{max}} = {rho_max:.3f}\\,\\ell_P^{{-4}}$')

ax2a.set_xlabel(r'$x/w$', fontsize=14)
ax2a.set_ylabel(r'$\rho(x)$ [$\ell_P^{-4}$]', fontsize=14)
ax2a.set_title('Densidad de Energía del Kink', fontsize=14)
ax2a.legend(loc='upper right', fontsize=10)
ax2a.set_xlim([-5, 5])
ax2a.set_ylim([0, rho_max * 1.2])
ax2a.grid(True, alpha=0.3)

# Panel derecho: Comparación con V(λ)
lam_range = np.linspace(0, 1, 500)
V_vals = V_lambda(lam_range)

ax2b.plot(lam_range, V_vals, 'b-', linewidth=2.5, label=r'$V(\lambda) = \sqrt{3}\,\lambda^2(1-\lambda)^2$')
ax2b.axvline(x=0.5, color='gray', linestyle='--', alpha=0.7, label=r'$\lambda = 0.5$ (barrera)')

# Marcar máximo
V_max = V0 / 16
ax2b.plot(0.5, V_max, 'ro', markersize=10)
ax2b.annotate(f'$V_{{max}} = {V_max:.4f}$', xy=(0.5, V_max), xytext=(0.65, V_max*1.2),
              arrowprops=dict(arrowstyle='->', color='red'), fontsize=11)

ax2b.set_xlabel(r'$\lambda$', fontsize=14)
ax2b.set_ylabel(r'$V(\lambda)$', fontsize=14)
ax2b.set_title('Potencial Efectivo', fontsize=14)
ax2b.legend(loc='upper right', fontsize=10)
ax2b.set_xlim([0, 1])
ax2b.grid(True, alpha=0.3)

# Texto con tensión superficial
ax2a.text(0.02, 0.98, f'Tensión superficial:\n$\\sigma = {sigma:.3f}\\,\\ell_P^{{-3}}$', 
          transform=ax2a.transAxes, fontsize=11, verticalalignment='top',
          bbox=dict(boxstyle='round', facecolor='white', alpha=0.9))

fig2.tight_layout()
fig2.savefig('paper3_fig2_energy_density.png', dpi=150, bbox_inches='tight')
print("  ✓ Guardada: paper3_fig2_energy_density.png")

# ============================================================
# FIGURA 3: Perfil Radial λ(r) para Agujero Negro
# ============================================================

print("Generando Figura 3: Perfil Radial BH...")

fig3, (ax3a, ax3b) = plt.subplots(1, 2, figsize=(14, 5))

r_h = 1  # Radio del horizonte (normalizado)
r = np.linspace(0.5, r_h + 10*w, 500)
lam_r = lambda_radial(r, r_h)
alpha_r = alpha_lambda(lam_r)

# Panel izquierdo: λ(r)
ax3a.plot(r, lam_r, 'b-', linewidth=2.5, label=r'$\lambda(r) = e^{-(r-r_h)/w}$')
ax3a.axvline(x=r_h, color='black', linestyle='-', linewidth=2, label=f'Horizonte ($r_h$)')
ax3a.axvline(x=r_h + w, color='orange', linestyle='--', alpha=0.7, label=f'$r_h + w$ (membrana)')
ax3a.axvline(x=r_h + 3*w, color='green', linestyle=':', alpha=0.7, label=f'$r_h + 3w$ (fin transición)')

ax3a.axhspan(0, 0.05, alpha=0.1, color='blue')
ax3a.axhspan(0.95, 1, alpha=0.1, color='red')

ax3a.set_xlabel(r'$r$ [unidades de $r_h$]', fontsize=14)
ax3a.set_ylabel(r'$\lambda(r)$', fontsize=14)
ax3a.set_title('Perfil Radial cerca del Horizonte', fontsize=14)
ax3a.legend(loc='upper right', fontsize=9)
ax3a.set_xlim([0.5, r_h + 8*w])
ax3a.set_ylim([0, 1.1])
ax3a.grid(True, alpha=0.3)

# Panel derecho: α(r)
ax3b.plot(r, alpha_r, 'r-', linewidth=2.5, label=r'$\alpha(r) = -\frac{1}{2} - \lambda(r)$')
ax3b.axvline(x=r_h, color='black', linestyle='-', linewidth=2, label='Horizonte')
ax3b.axhline(y=-0.5, color='blue', linestyle=':', alpha=0.7, label=r'$\alpha_{LQG} = -1/2$')
ax3b.axhline(y=-1.5, color='orange', linestyle=':', alpha=0.7, label=r'$\alpha_{Holo} = -3/2$')

ax3b.set_xlabel(r'$r$ [unidades de $r_h$]', fontsize=14)
ax3b.set_ylabel(r'$\alpha(r)$', fontsize=14)
ax3b.set_title('Corrección Logarítmica Espacial', fontsize=14)
ax3b.legend(loc='upper right', fontsize=9)
ax3b.set_xlim([0.5, r_h + 8*w])
ax3b.set_ylim([-1.7, -0.3])
ax3b.grid(True, alpha=0.3)

fig3.tight_layout()
fig3.savefig('paper3_fig3_radial_profile.png', dpi=150, bbox_inches='tight')
print("  ✓ Guardada: paper3_fig3_radial_profile.png")

# ============================================================
# FIGURA 4: Estructura de Fases Espacial (Diagrama)
# ============================================================

print("Generando Figura 4: Estructura de Fases...")

fig4, ax4 = plt.subplots(figsize=(12, 8))

# Crear colormap personalizado
colors_lqg = plt.cm.Blues(np.linspace(0.3, 0.7, 100))
colors_trans = plt.cm.Oranges(np.linspace(0.3, 0.7, 100))
colors_holo = plt.cm.Reds(np.linspace(0.3, 0.7, 100))

# Dibujar regiones
# Región LQG (exterior)
rect_lqg = FancyBboxPatch((0, 0), 12, 8, boxstyle="round,pad=0.1",
                           facecolor='lightblue', edgecolor='blue', linewidth=2, alpha=0.5)
ax4.add_patch(rect_lqg)

# Región de transición
circle_trans = plt.Circle((6, 4), 2.5, facecolor='lightyellow', edgecolor='orange', linewidth=2, alpha=0.7)
ax4.add_patch(circle_trans)

# Horizonte (centro)
circle_holo = plt.Circle((6, 4), 1.5, facecolor='lightcoral', edgecolor='red', linewidth=3, alpha=0.8)
ax4.add_patch(circle_holo)

# Singularidad
circle_sing = plt.Circle((6, 4), 0.3, facecolor='black', edgecolor='black')
ax4.add_patch(circle_sing)

# Etiquetas
ax4.text(6, 4, '?', fontsize=20, ha='center', va='center', color='white', fontweight='bold')
ax4.text(6, 2.2, 'Horizonte\n$\\lambda = 1$\n$\\alpha = -3/2$', fontsize=11, ha='center', va='center',
         bbox=dict(boxstyle='round', facecolor='white', alpha=0.9))
ax4.text(6, 6.2, 'Transición\n$w \\approx 0.54\\,\\ell_P$', fontsize=11, ha='center', va='center',
         bbox=dict(boxstyle='round', facecolor='white', alpha=0.9))
ax4.text(10, 7, 'Región LQG\n$\\lambda \\to 0$\n$\\alpha \\to -1/2$', fontsize=11, ha='center', va='center',
         bbox=dict(boxstyle='round', facecolor='white', alpha=0.9))

# Flechas indicando dirección de λ
ax4.annotate('', xy=(6, 5.5), xytext=(6, 6.8),
             arrowprops=dict(arrowstyle='->', color='black', lw=2))
ax4.annotate('', xy=(8.5, 4), xytext=(10, 4),
             arrowprops=dict(arrowstyle='->', color='black', lw=2))
ax4.text(10.5, 4, '$\\lambda$ decrece', fontsize=10, va='center')

# Escala
ax4.plot([0.5, 0.5 + 3*w*10], [0.5, 0.5], 'k-', linewidth=3)
ax4.text(0.5 + 1.5*w*10, 0.2, f'$3w \\approx 1.6\\,\\ell_P$', fontsize=10, ha='center')

# Leyenda manual
legend_elements = [
    plt.Line2D([0], [0], marker='s', color='w', markerfacecolor='lightblue', markersize=15, label='LQG ($\\lambda \\to 0$)'),
    plt.Line2D([0], [0], marker='s', color='w', markerfacecolor='lightyellow', markersize=15, label='Transición'),
    plt.Line2D([0], [0], marker='s', color='w', markerfacecolor='lightcoral', markersize=15, label='Holográfico ($\\lambda = 1$)'),
]
ax4.legend(handles=legend_elements, loc='lower right', fontsize=11)

ax4.set_xlim([0, 12])
ax4.set_ylim([0, 8])
ax4.set_aspect('equal')
ax4.axis('off')
ax4.set_title('Paper 3, Fig. 4: Estructura de Fases Espacial alrededor de Agujero Negro', fontsize=14, pad=20)

# Texto explicativo
explanation = (
    "La transición LQG → Holográfico ocurre en capa de\n"
    f"grosor $w = {w:.2f}\\,\\ell_P$ alrededor del horizonte.\n"
    "No hay firewall: $\\rho(r_h) = 0$"
)
ax4.text(0.5, 1.5, explanation, fontsize=10,
         bbox=dict(boxstyle='round', facecolor='white', alpha=0.9))

fig4.tight_layout()
fig4.savefig('paper3_fig4_phase_structure.png', dpi=150, bbox_inches='tight')
print("  ✓ Guardada: paper3_fig4_phase_structure.png")

# ============================================================
# FIGURA BONUS: Resumen de resultados
# ============================================================

print("Generando Figura Bonus: Resumen...")

fig5, axes = plt.subplots(2, 2, figsize=(14, 10))

# Panel 1: Kink
ax = axes[0, 0]
x = np.linspace(-5*w, 5*w, 500)
ax.plot(x/w, lambda_kink(x), 'b-', linewidth=2)
ax.axhline(y=0.5, color='gray', linestyle='--', alpha=0.5)
ax.set_xlabel(r'$x/w$')
ax.set_ylabel(r'$\lambda(x)$')
ax.set_title(r'(a) Solución Kink: $\lambda(x) = \frac{1}{1+e^{-x/w}}$')
ax.grid(True, alpha=0.3)
ax.set_xlim([-5, 5])
ax.set_ylim([0, 1])

# Panel 2: Energía
ax = axes[0, 1]
ax.fill_between(x/w, rho_kink(x), alpha=0.3, color='red')
ax.plot(x/w, rho_kink(x), 'r-', linewidth=2)
ax.set_xlabel(r'$x/w$')
ax.set_ylabel(r'$\rho(x)$ [$\ell_P^{-4}$]')
ax.set_title(r'(b) Densidad: $\rho = \frac{\sqrt{3}}{8}\mathrm{sech}^4(\frac{x}{2w})$')
ax.grid(True, alpha=0.3)
ax.set_xlim([-5, 5])

# Panel 3: Perfil radial
ax = axes[1, 0]
r = np.linspace(0.8, 1 + 6*w, 500)
ax.plot(r, lambda_radial(r, 1), 'b-', linewidth=2, label=r'$\lambda(r)$')
ax.plot(r, -alpha_lambda(lambda_radial(r, 1)), 'r--', linewidth=2, label=r'$-\alpha(r)$')
ax.axvline(x=1, color='black', linestyle='-', linewidth=2, alpha=0.5)
ax.set_xlabel(r'$r/r_h$')
ax.set_ylabel('Valor')
ax.set_title('(c) Perfiles Radiales cerca del Horizonte')
ax.legend()
ax.grid(True, alpha=0.3)

# Panel 4: Tabla de resultados
ax = axes[1, 1]
ax.axis('off')

table_data = [
    ['Cantidad', 'Fórmula', 'Valor'],
    ['Anchura', r'$w = 1/\sqrt{2V_0}$', f'{w:.3f} ℓ_P'],
    ['Transición', r'$\Delta x \approx 6w$', '3.2 ℓ_P'],
    ['Tensión', r'$\sigma = \sqrt{2V_0}/6$', f'{sigma:.3f} ℓ_P⁻³'],
    ['ρ_max', r'$\sqrt{3}/8$', f'{rho_max:.3f} ℓ_P⁻⁴'],
    ['Back-reaction', r'$\delta g/g$', '~m_P/M'],
    ['Firewall', '—', 'NO (w finito)'],
]

table = ax.table(cellText=table_data, loc='center', cellLoc='center',
                 colWidths=[0.3, 0.4, 0.3])
table.auto_set_font_size(False)
table.set_fontsize(11)
table.scale(1.2, 1.8)

# Colorear header
for i in range(3):
    table[(0, i)].set_facecolor('#4472C4')
    table[(0, i)].set_text_props(color='white', fontweight='bold')

ax.set_title('(d) Resumen de Resultados Derivados', fontsize=12, pad=20)

fig5.suptitle('KAELION Paper 3: Extensión Espacial del Parámetro λ', fontsize=16, fontweight='bold')
fig5.tight_layout()
fig5.savefig('paper3_fig_summary.png', dpi=150, bbox_inches='tight')
print("  ✓ Guardada: paper3_fig_summary.png")

# ============================================================
# RESUMEN
# ============================================================

print("\n" + "=" * 50)
print("FIGURAS GENERADAS")
print("=" * 50)
print("1. paper3_fig1_kink_profile.png    - Perfil kink λ(x)")
print("2. paper3_fig2_energy_density.png  - Densidad ρ(x) y V(λ)")
print("3. paper3_fig3_radial_profile.png  - Perfil radial λ(r), α(r)")
print("4. paper3_fig4_phase_structure.png - Estructura de fases")
print("5. paper3_fig_summary.png          - Resumen (bonus)")
print("=" * 50)

plt.show()
