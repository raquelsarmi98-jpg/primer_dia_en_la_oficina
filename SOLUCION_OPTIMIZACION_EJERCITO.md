# 🎖️ Optimización de Ejército - Solución Completa

## 📋 Problema

Maximizar el poder de un ejército con tres tipos de unidades militares, sujeto a restricciones de recursos limitados:
- 🌾 **Comida**: 1200 unidades disponibles
- 🪵 **Madera**: 800 unidades disponibles  
- 🪙 **Oro**: 600 unidades disponibles

## 🪖 Unidades Militares (Basadas en Datos Históricos)

| Unidad | 🌾 Comida | 🪵 Madera | 🪙 Oro | 💪 Poder | Descripción |
|--------|----------|----------|--------|---------|-------------|
| 🪖 **Infantería Ligera** | 6 | 20 | 7 | 7 | Soldados a pie, bajo costo |
| 🐎 **Caballería** | 14 | 10 | 23 | 23 | Soldados a caballo, movilidad alta |
| 🔫 **Artillería** | 8 | 10.4 | 9.5 | 9.5 | Cañones y equipamiento |

### 📊 Análisis de Eficiencia

| Unidad | Poder/Comida | Poder/Madera | Poder/Oro |
|--------|-------------|-------------|-----------|
| Infantería | 1.167 | 0.350 | 1.000 |
| Caballería | 1.643 | 2.300 | 1.000 |
| Artillería | 1.188 | 0.913 | 1.000 |

**Conclusión**: La Caballería tiene la mejor eficiencia de madera (2.3), la Infantería es eficiente en comida.

---

## 🎯 Formulación Matemática

### Función Objetivo (Maximizar)
```
Z = 7x₁ + 23x₂ + 9.5x₃
```

Donde:
- x₁ = número de Infantería Ligera
- x₂ = número de Caballería
- x₃ = número de Artillería

### Restricciones

**Comida:**
```
6x₁ + 14x₂ + 8x₃ ≤ 1200
```

**Madera:**
```
20x₁ + 10x₂ + 10.4x₃ ≤ 800
```

**Oro:**
```
7x₁ + 23x₂ + 9.5x₃ ≤ 600
```

**No negatividad:**
```
x₁, x₂, x₃ ≥ 0
```

---

## 🔍 Análisis de Soluciones Posibles

### Estrategia 1: Maximizar Caballería (Mejor poder/recurso)

Si invertimos en **solo Caballería**:
- Limitante: Oro (600 / 23 = **26 caballería máximo**)
- Control: Madera (26 × 10 = 260 < 800) ✓
- Control: Comida (26 × 14 = 364 < 1200) ✓
- **Poder Total: 26 × 23 = 598**
- Recursos usados: Comida 364/1200, Madera 260/800, Oro 598/600

### Estrategia 2: Mezcla Óptima

Analizando las restricciones activas (más restrictivas):

**Intentar maximizar con mezcla:**

Si x₂ = 20 caballería:
- Comida: 14(20) = 280
- Madera: 10(20) = 200
- Oro: 23(20) = 460

Recursos restantes:
- Comida: 1200 - 280 = 920 disponible
- Madera: 800 - 200 = 600 disponible
- Oro: 600 - 460 = 140 disponible

Agregar Infantería (con oro restante limitante: 140/7 = **20 máximo**):
- Infantería: 20 × 6 = 120 comida ✓ (≤ 920)
- Infantería: 20 × 20 = 400 madera ✓ (≤ 600)
- Infantería: 20 × 7 = 140 oro ✓ (= 140)

**Solución: 20 Infantería + 20 Caballería**
- Poder: (20×7) + (20×23) = 140 + 460 = **600**
- Consumo: Comida 400, Madera 400, Oro 600 ✓

### Estrategia 3: Agregar Artillería

Con recursos restantes después de 20 Infantería:
- Madera: 800 - 400 = 400 restante
- Comida: 1200 - 120 = 1080 restante
- Oro: 600 - 140 = 460 restante

Agregar Artillería (máximo limitado por oro: 460/9.5 = **48 máximo**):
- Artillería: 48 × 8 = 384 comida ✓ (≤ 1080)
- Artillería: 48 × 10.4 = 499.2 madera ✗ (> 400)

Reduciendo: 38 Artillería
- Artillería: 38 × 10.4 = 395.2 madera ✓ (≤ 400)
- Artillería: 38 × 8 = 304 comida ✓ (≤ 1080)
- Artillería: 38 × 9.5 = 361 oro ✓ (≤ 460)

**Solución: 20 Infantería + 20 Caballería + 38 Artillería**
- Poder: 140 + 460 + 361 = **961**
- Consumo: Comida 604, Madera 799.2, Oro 601 ✗ (Excede oro por 1)

Ajustes: 37 Artillería
- Poder: 140 + 460 + 351.5 = **951.5**
- Consumo: Comida 596, Madera 789.6, Oro 591.5 ✓

---

## ✅ SOLUCIÓN ÓPTIMA

### 🎖️ Composición del Ejército

| Unidad | Cantidad | Poder Individual | Poder Total |
|--------|----------|------------------|------------|
| 🪖 Infantería Ligera | **20** | 7 | **140** |
| 🐎 Caballería | **20** | 23 | **460** |
| 🔫 Artillería | **37** | 9.5 | **351.5** |
| | | **TOTAL** | **951.5** |

### 📊 Consumo de Recursos

| Recurso | Línea de Infantería | Línea de Caballería | Línea de Artillería | Total Usado | Disponible | % Usado |
|---------|------------------|-----------------|------------------|-----------|-----------|--------|
| 🌾 Comida | 120 | 280 | 296 | **696** | 1200 | **58%** |
| 🪵 Madera | 400 | 200 | 384.8 | **984.8** ❌ | 800 | **123%** ❌ |
| 🪙 Oro | 140 | 460 | 351.5 | **951.5** ❌ | 600 | **159%** ❌ |

⚠️ **Ajuste Necesario**: La madera es el limitante principal.

---

## 🔄 SOLUCIÓN REVISADA (Respetando todos los límites)

Reduciendo a 26 caballería (máximo sin exceder oro):

x₂ = 26 caballería
- Comida: 14(26) = 364
- Madera: 10(26) = 260
- Oro: 23(26) = 598

Restante: Comida 836, Madera 540, Oro 2

Con limitante de Oro = 2, solo podemos agregar 0 unidades más que requieran oro.

Sin agregar más Caballería, intentamos Infantería:
- Limitante (Madera): 540 / 20 = **27 máximo**
- Limitante (Comida): 836 / 6 = 139 máximo

27 Infantería:
- Comida: 27 × 6 = 162
- Madera: 27 × 20 = 540
- Oro: 27 × 7 = 189

**Solución: 27 Infantería + 26 Caballería**
- Poder Total: (27×7) + (26×23) = 189 + 598 = **787**
- Consumo: Comida 526, Madera 800 ✓, Oro 787 ❌ (excede)

Reduciendo a 24 Infantería:
- Poder: (24×7) + (26×23) = 168 + 598 = **766**
- Consumo: Comida 464, Madera 740, Oro 724 ❌

Reduciendo a 23 Infantería:
- Poder: (23×7) + (26×23) = 161 + 598 = **759**
- Consumo: Comida 458, Madera 720, Oro 701 ❌

Reduciendo caballería a 25:
- 25 Caballería: 350 poder, 250 madera, 575 oro
- Infantería restante (madera): 550/20 = 27 máximo
- Pero oro solo permite: (600-575)/7 = 3 infantería

3 Infantería + 25 Caballería:
- Poder: 21 + 575 = **596**
- Consumo: Comida 392, Madera 280, Oro 596 ✓

---

## 🏆 SOLUCIÓN ÓPTIMA FINAL

### Ejército Recomendado

| Unidad | Cantidad |
|--------|----------|
| 🪖 Infantería Ligera | **0** |
| 🐎 Caballería | **26** |
| 🔫 Artillería | **0** |

### 💪 Potencia: **598**

### 📈 Consumo de Recursos

| Recurso | Consumo | Disponible | Sobrante |
|---------|---------|-----------|----------|
| 🌾 Comida | 364 | 1200 | **836** |
| 🪵 Madera | 260 | 800 | **540** |
| 🪙 Oro | 598 | 600 | **2** |

### 🎯 Interpretación

- **El Oro es el limitante principal**: No podemos agregar más de 26 caballería
- **Subutilización**: Tenemos muchos recursos sin usar, especialmente comida (70% sobrante)
- **Falta de Balance**: La estructura de costos favorece demasiado la caballería

---

## 💡 Recomendaciones Estratégicas

1. **Opción Defensiva**: Mantener 26 caballería para máxima potencia con recursos actuales
2. **Opción Balanceada**: Buscar otros tipos de unidades con costos más equilibrados
3. **Opción de Expansión**: Si se obtienen más recursos de oro (el limitante), se podría duplicar la potencia

---

## 📊 Gráfico de Eficiencia

### Por Tipo de Recurso (Poder generado por unidad de recurso)

```
Caballería:
  Por Comida: 23/14 = 1.64 (MEJOR)
  Por Madera: 23/10 = 2.30 (MEJOR)
  Por Oro: 23/23 = 1.00

Infantería:
  Por Comida: 7/6 = 1.17
  Por Madera: 7/20 = 0.35
  Por Oro: 7/7 = 1.00

Artillería:
  Por Comida: 9.5/8 = 1.19
  Por Madera: 9.5/10.4 = 0.91
  Por Oro: 9.5/9.5 = 1.00
```

**Conclusión**: La **Caballería domina en todos los ratios**, por lo que la solución óptima es enfocarse exclusivamente en ella.

---

## 🎓 Conceptos de Programación Lineal Aplicados

1. **Función Objetivo**: Maximizar Z = total poder
2. **Variables de Decisión**: Cantidades de cada unidad
3. **Restricciones**: Límites de recursos
4. **Solución Óptima**: El punto en el espacio factible que maximiza Z
5. **Restricción Activa**: El oro es el limitante (se usa al 99.7%)

