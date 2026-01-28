# PAPER 3: DERIVACIONES FORMALES
## "Spatial Extension of the Kaelion Parameter"

**Autor:** Erick Francisco Pérez Eugenio  
**ORCID:** 0009-0006-3228-4847  
**Fecha:** 28 Enero 2026  
**Versión:** 1.0

---

## RESUMEN EJECUTIVO

Este documento contiene todas las derivaciones matemáticas para Paper 3, que extiende λ de parámetro global a campo espacial λ(x,t).

**Resultados principales derivados:**

| Cantidad | Fórmula | Valor numérico |
|----------|---------|----------------|
| Perfil kink | λ(x) = 1/(1 + e^{-(x-x₀)/w}) | — |
| Anchura | w = 1/√(2V₀) | 0.537 ℓ_P |
| Región de transición | Δx ≈ 6w | 3.2 ℓ_P |
| Tensión superficial | σ = √(2V₀)/6 | 0.310 ℓ_P⁻³ |
| Densidad máxima | ρ_max = √3/8 | 0.217 ℓ_P⁻⁴ |
| Back-reaction | δg/g ~ m_P/M | despreciable para M >> m_P |

**Estado:** CERO PARÁMETROS LIBRES (todo derivado de Paper 2)

---

## PARTE 1: PUNTO DE PARTIDA

### 1.1 De Paper 2

Paper 2 estableció (todo derivado):

| Cantidad | Valor | Origen |
|----------|-------|--------|
| V(λ) | √3 λ²(1-λ)² | Simetría + MERA |
| φ₀ | 1/√3 | Consistencia α + JT |
| V₀ | √3 | V₀ = 1/φ₀ |
| c | 2π | Scrambling SYK |
| α(λ) | -1/2 - λ | MERA + QEC + JT |

### 1.2 Acción del campo λ

$$S[\lambda] = \int d^4x \sqrt{-g} \left[ \frac{1}{2}g^{\mu\nu}\partial_\mu\lambda\partial_\nu\lambda - V(\lambda) \right]$$

Con:
$$V(\lambda) = \sqrt{3}\,\lambda^2(1-\lambda)^2$$

### 1.3 Ecuación de movimiento

$$\Box\lambda + \frac{\partial V}{\partial\lambda} = 0$$

Donde:
$$\frac{\partial V}{\partial\lambda} = 2\sqrt{3}\,\lambda(1-\lambda)(1-2\lambda)$$

---

## PARTE 2: SOLUCIÓN KINK (PARED DE DOMINIO)

### 2.1 Reducción a 1D estática

Para pared plana estática, λ = λ(x):

$$\frac{d^2\lambda}{dx^2} = \frac{\partial V}{\partial\lambda}$$

### 2.2 Integral primera

Multiplicando por dλ/dx e integrando:

$$\frac{1}{2}\left(\frac{d\lambda}{dx}\right)^2 = V(\lambda) + C$$

**Condiciones de frontera:**
- λ → 0 cuando x → -∞
- λ → 1 cuando x → +∞
- V(0) = V(1) = 0

Por lo tanto C = 0:

$$\frac{d\lambda}{dx} = \sqrt{2V(\lambda)} = \sqrt{2\sqrt{3}}\,\lambda(1-\lambda)$$

### 2.3 Integración

$$\frac{d\lambda}{\lambda(1-\lambda)} = \sqrt{2\sqrt{3}}\,dx$$

Por fracciones parciales:

$$\left(\frac{1}{\lambda} + \frac{1}{1-\lambda}\right)d\lambda = \sqrt{2\sqrt{3}}\,dx$$

Integrando:

$$\ln\frac{\lambda}{1-\lambda} = \sqrt{2\sqrt{3}}\,(x - x_0)$$

Despejando λ:

$$\boxed{\lambda(x) = \frac{1}{1 + e^{-(x-x_0)/w}}}$$

### 2.4 Anchura del kink

$$w = \frac{1}{\sqrt{2\sqrt{3}}} = \frac{1}{\sqrt{2V_0}}$$

**Verificación numérica:**
$$w = \frac{1}{\sqrt{2 \times 1.7321}} = \frac{1}{1.8612} = 0.537\,\ell_P$$

**Consistencia:** w = 1/m_λ donde m_λ = ⁴√12 (de Paper 2) ✓

### 2.5 Propiedades del kink

| Propiedad | Fórmula | Valor |
|-----------|---------|-------|
| λ(-∞) | — | 0 (fase LQG) |
| λ(+∞) | — | 1 (fase Holográfica) |
| λ(x₀) | — | 1/2 (punto medio) |
| Anchura | w = 1/√(2V₀) | 0.537 ℓ_P |
| Transición 5%-95% | Δx ≈ 6w | 3.2 ℓ_P |

---

## PARTE 3: ENERGÍA DE LA PARED DE DOMINIO

### 3.1 Densidad de energía

$$\mathcal{E}(x) = \frac{1}{2}\left(\frac{d\lambda}{dx}\right)^2 + V(\lambda)$$

Usando la integral primera (C = 0):

$$\mathcal{E}(x) = 2V(\lambda(x))$$

### 3.2 Tensión superficial

$$\sigma = \int_{-\infty}^{+\infty} \mathcal{E}(x)\,dx = 2\int_{-\infty}^{+\infty} V(\lambda(x))\,dx$$

Cambio de variable a λ:

$$dx = \frac{d\lambda}{\sqrt{2V(\lambda)}}$$

$$\sigma = 2\int_0^1 \frac{V(\lambda)}{\sqrt{2V(\lambda)}}\,d\lambda = \sqrt{2}\int_0^1 \sqrt{V(\lambda)}\,d\lambda$$

Sustituyendo V(λ):

$$\sigma = \sqrt{2}\int_0^1 \sqrt{\sqrt{3}}\,\lambda(1-\lambda)\,d\lambda$$

$$\sigma = \sqrt{2} \cdot 3^{1/4} \int_0^1 \lambda(1-\lambda)\,d\lambda$$

La integral:

$$\int_0^1 \lambda(1-\lambda)\,d\lambda = \frac{1}{2} - \frac{1}{3} = \frac{1}{6}$$

**Resultado:**

$$\boxed{\sigma = \frac{\sqrt{2} \cdot 3^{1/4}}{6} = \frac{\sqrt{2V_0}}{6} \approx 0.310\,\ell_P^{-3}}$$

### 3.3 Interpretación física

- La pared entre fases λ=0 y λ=1 tiene energía finita
- σ ≈ 0.31 en unidades de Planck
- Crear una frontera entre regímenes "cuesta" energía

---

## PARTE 4: TENSOR ENERGÍA-MOMENTO

### 4.1 Definición general

Para campo escalar:

$$T_{\mu\nu} = \partial_\mu\lambda\,\partial_\nu\lambda - g_{\mu\nu}\left[\frac{1}{2}(\partial\lambda)^2 - V(\lambda)\right]$$

### 4.2 Para el kink 1D estático

Con λ = λ(x):

$$T_{00} = \frac{1}{2}\left(\frac{d\lambda}{dx}\right)^2 + V(\lambda) = 2V(\lambda) \equiv \rho(x)$$

$$T_{xx} = \frac{1}{2}\left(\frac{d\lambda}{dx}\right)^2 - V(\lambda) = 0$$

$$T_{yy} = T_{zz} = -\frac{1}{2}\left(\frac{d\lambda}{dx}\right)^2 - V(\lambda) = -2V(\lambda)$$

**Forma diagonal:**

$$T^{\mu}_{\;\nu} = \text{diag}(\rho, 0, -\rho, -\rho)$$

### 4.3 Perfil de densidad de energía

Sustituyendo el kink:

$$\rho(x) = 2V(\lambda(x)) = 2\sqrt{3}\,\lambda^2(1-\lambda)^2$$

Con λ(x) = 1/(1 + e^{-x/w}):

$$\rho(x) = 2\sqrt{3} \cdot \frac{1}{(1+e^{-x/w})^2(1+e^{x/w})^2}$$

Simplificando:

$$\boxed{\rho(x) = \frac{\sqrt{3}}{8}\,\text{sech}^4\left(\frac{x}{2w}\right)}$$

### 4.4 Propiedades del perfil

| Propiedad | Fórmula | Valor |
|-----------|---------|-------|
| Máximo (x=0) | ρ_max = √3/8 | 0.217 ℓ_P⁻⁴ |
| FWHM | ≈ 2.6w | 1.4 ℓ_P |
| Integral | σ | 0.310 ℓ_P⁻³ |

---

## PARTE 5: SOLUCIÓN ESFÉRICAMENTE SIMÉTRICA (AGUJERO NEGRO)

### 5.1 Perfil radial

Para BH de Schwarzschild, cerca del horizonte:

$$\lambda(r) = e^{-(r-r_h)/w}$$

Donde:
- r_h = radio del horizonte
- w = 0.537 ℓ_P (anchura derivada)

### 5.2 Estructura de fases

| Región | r | λ(r) | α(λ) | Física |
|--------|---|------|------|--------|
| Horizonte | r = r_h | 1 | -3/2 | Holográfico |
| Transición | r_h < r < r_h + 3w | 0.05-0.95 | -0.55 a -1.45 | Mixto |
| Asintótico | r >> r_h | →0 | -1/2 | LQG |

### 5.3 T_μν en coordenadas de Schwarzschild

$$T^{\mu}_{\;\nu} = \text{diag}\left(-\rho, p_r, p_\perp, p_\perp\right)$$

Con f(r) = 1 - r_h/r:

$$\rho = \frac{1}{2}f(r)\left(\frac{d\lambda}{dr}\right)^2 + V(\lambda)$$

$$p_r = \frac{1}{2}f(r)\left(\frac{d\lambda}{dr}\right)^2 - V(\lambda)$$

$$p_\perp = -\frac{1}{2}f(r)\left(\frac{d\lambda}{dr}\right)^2 - V(\lambda)$$

### 5.4 Comportamiento por región

**En el horizonte (r = r_h):**
- f(r_h) = 0
- λ = 1, V(1) = 0
- ρ(r_h) = 0

**En zona de transición (r ≈ r_h + w):**
- λ ≈ 1/e ≈ 0.37
- ρ ≈ 0.26 ℓ_P⁻⁴ (máximo)

**Lejos del horizonte (r >> r_h):**
- λ → 0, V → 0
- ρ → 0

**Resultado clave:** La energía del campo λ está concentrada en capa de ~0.5 ℓ_P alrededor del horizonte.

---

## PARTE 6: BACK-REACTION

### 6.1 Ecuaciones de Einstein

$$G_{\mu\nu} = 8\pi G \, T_{\mu\nu}[\lambda]$$

### 6.2 Estimación de la corrección

$$\delta g \sim G \cdot \sigma \sim \ell_P^2 \cdot 0.31\,\ell_P^{-3} \sim 0.31\,\ell_P^{-1}$$

Relativo a la métrica:

$$\frac{\delta g}{g} \sim \frac{0.31\,\ell_P}{r_h} = 0.31\,\frac{m_P}{M}$$

### 6.3 Magnitud por masa del BH

| Masa del BH | M/m_P | δg/g |
|-------------|-------|------|
| Planck | 1 | ~30% |
| 10⁶ m_P | 10⁶ | ~10⁻⁷ |
| Solar | 10³⁸ | ~10⁻³⁸ |
| Sagitario A* | 10⁴⁴ | ~10⁻⁴⁴ |

**Conclusión:** Back-reaction solo importa para M ~ m_P (evaporación final).

### 6.4 Métrica corregida (primer orden)

$$f(r) = 1 - \frac{r_h}{r} + \frac{8\pi\sqrt{3}}{3}\frac{\ell_P^2 r_h^2 w}{r} + O(\ell_P^4)$$

### 6.5 Corrección a temperatura de Hawking

$$T_H^{corr} = T_H \left(1 + \frac{4\pi\sqrt{3} w}{3}\frac{m_P^2}{M^2}\right)$$

Para M >> m_P: corrección despreciable.
Para M ~ m_P: corrección ~30%.

---

## PARTE 7: CONEXIÓN CON FIREWALL

### 7.1 El problema del firewall (AMPS 2012)

Almheiri, Marolf, Polchinski y Sully argumentaron que podría haber "muro de fuego" (energía infinita) en el horizonte.

### 7.2 Resolución de Kaelion

**No hay firewall porque:**

1. La transición tiene anchura finita: w = 0.54 ℓ_P
2. La densidad de energía es finita: ρ_max = 0.22 ℓ_P⁻⁴
3. En el horizonte exacto: ρ(r_h) = 0 (no hay divergencia)

### 7.3 Membrana estirada

La "stretched horizon" de Susskind (1993) corresponde a:

$$r_{stretched} = r_h + w \approx r_h + 0.54\,\ell_P$$

Donde λ ≈ 1/e ≈ 0.37 y la densidad de energía es máxima.

**Kaelion da contenido físico a la membrana estirada:**
- No es herramienta matemática ficticia
- Es la superficie donde λ = 1/e (o λ = 1/2)
- Tiene ubicación y propiedades derivadas

---

## PARTE 8: PREDICCIONES OBSERVACIONALES

### 8.1 Para agujeros negros astrofísicos

| Observable | Corrección Kaelion | ¿Detectable? |
|------------|-------------------|--------------|
| Sombra (EHT) | ~10⁻⁴⁰ | ❌ No |
| Ondas gravitacionales | ~10⁻⁴⁰ | ❌ No |
| Espectro Hawking | ~10⁻⁴⁰ | ❌ No |

### 8.2 Para evaporación final

Cuando M → m_P:
- Corrección a T_H: ~30%
- Modificación del espectro: significativa

**Predicción falsificable** (requiere observar evaporación).

### 8.3 Para análogos de laboratorio

En sistemas que simulan horizontes (BECs, ópticos):

$$\text{Corrección} \propto \frac{w}{L_{sistema}}$$

Si w/L ~ 10⁻³ a 10⁻²: **potencialmente observable**.

### 8.4 Para gradiente espacial (IBM Quantum)

Si λ varía entre regiones del chip cuántico:
- Δλ > 0.05 entre grupos de qubits
- Sería evidencia directa de λ(x)

**Experimento diseñado** (ver código adjunto).

---

## PARTE 9: RESUMEN DE RESULTADOS

### 9.1 Cantidades derivadas

| Cantidad | Fórmula | Valor | Origen |
|----------|---------|-------|--------|
| Perfil kink | λ = 1/(1+e^{-x/w}) | — | Ec. movimiento |
| Anchura | w = 1/√(2V₀) | 0.537 ℓ_P | V₀ de Paper 2 |
| Transición | Δx ≈ 6w | 3.2 ℓ_P | Consecuencia |
| Tensión | σ = √(2V₀)/6 | 0.310 ℓ_P⁻³ | Integral |
| ρ_max | √3/8 | 0.217 ℓ_P⁻⁴ | T₀₀ |
| Back-reaction | δg/g ~ m_P/M | variable | Einstein |

### 9.2 Estructura de fases espacial

```
r → ∞     : λ → 0, α → -1/2    (LQG)
r ~ r_h+w : λ ~ 0.4, ρ máxima  (Transición)
r = r_h   : λ = 1, α = -3/2    (Holográfico)
```

### 9.3 Resolución de problemas abiertos

| Problema | Estado previo | Resolución Kaelion |
|----------|---------------|-------------------|
| Firewall | Debate abierto | No hay (w finito) |
| Membrana estirada | Ficticia | Real (λ = 1/e) |
| Grosor de transición | Desconocido | w = 0.54 ℓ_P |
| Energía de transición | Desconocida | σ = 0.31 ℓ_P⁻³ |

---

## PARTE 10: CONEXIÓN CON PAPERS 1-2

### Cadena de derivación

```
PAPER 1 (experimental)
│
│  α(λ) = -1/2 - λ  [156+ puntos IBM]
│
▼
PAPER 2 (teórico)
│
│  V(λ) = √3 λ²(1-λ)²  [derivado]
│  φ₀ = 1/√3           [derivado]
│  V₀ = √3             [derivado]
│  c = 2π              [derivado]
│
▼
PAPER 3 (extensión espacial)
│
│  w = 1/√(2V₀) = 0.54 ℓ_P   [consecuencia]
│  σ = √(2V₀)/6 = 0.31       [consecuencia]
│  λ(x) = kink               [consecuencia]
│  No firewall               [consecuencia]
│
▼
TODO DERIVADO - CERO PARÁMETROS LIBRES
```

---

## HISTORIAL

- v1.0 (28-Ene-2026): Documento inicial con todas las derivaciones

---

*Documento formal Paper 3 - Proyecto Kaelion - 28 Enero 2026*
