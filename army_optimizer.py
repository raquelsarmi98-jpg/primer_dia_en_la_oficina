"""
Optimizador de Ejército - Maximizar poder con recursos limitados
Usa programación lineal para encontrar la combinación óptima de unidades
"""

from scipy.optimize import linprog
import numpy as np

# Definición de unidades
# Formato: [costo_comida, costo_madera, costo_oro, poder]
unidades = {
    'Espadachín': {'comida': 60, 'madera': 200, 'oro': 70, 'poder': 70},
    'Arquero': {'comida': 80, 'madera': 104, 'oro': 95, 'poder': 95},
    'Jinete': {'comida': 1400, 'madera': 100, 'oro': 230, 'poder': 230}
}

# Recursos disponibles
recursos = {
    'comida': 1200,
    'madera': 800,
    'oro': 600
}

print("=" * 70)
print("OPTIMIZADOR DE EJÉRCITO - MAXIMIZAR PODER")
print("=" * 70)
print("\n📊 INFORMACIÓN DE UNIDADES:")
print("-" * 70)
for nombre, stats in unidades.items():
    print(f"\n{nombre}:")
    print(f"  🌾 Comida: {stats['comida']}")
    print(f"  🪵 Madera: {stats['madera']}")
    print(f"  🪙 Oro: {stats['oro']}")
    print(f"  💪 Poder: {stats['poder']}")
    print(f"  ⚔️ Eficiencia (poder/comida): {stats['poder']/stats['comida']:.3f}")

print(f"\n📦 RECURSOS DISPONIBLES:")
print("-" * 70)
print(f"  🌾 Comida: {recursos['comida']}")
print(f"  🪵 Madera: {recursos['madera']}")
print(f"  🪙 Oro: {recursos['oro']}")

# Configurar problema de programación lineal
# Maximizar: 70*x1 + 95*x2 + 230*x3
# Restricciones:
#   60*x1 + 80*x2 + 1400*x3 <= 1200 (comida)
#   200*x1 + 104*x2 + 100*x3 <= 800 (madera)
#   70*x1 + 95*x2 + 230*x3 <= 600 (oro)

# Para linprog, debemos minimizar, así que negamos los coeficientes de poder
c = [-70, -95, -230]  # Negativo porque linprog minimiza

# Matriz de restricciones (desigualdades)
A_ub = [
    [60, 80, 1400],      # Restricción de comida
    [200, 104, 100],     # Restricción de madera
    [70, 95, 230]        # Restricción de oro
]

b_ub = [
    recursos['comida'],
    recursos['madera'],
    recursos['oro']
]

# Límites de variables (no negativas)
x_bounds = (0, None)
bounds = [x_bounds, x_bounds, x_bounds]

# Resolver
resultado = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method='highs')

print(f"\n{'=' * 70}")
print("🎯 SOLUCIÓN ÓPTIMA (SOLUCIÓN CONTINUA):")
print("=" * 70)

if resultado.success:
    x1, x2, x3 = resultado.x
    power_continuo = -resultado.fun
    
    print(f"\n  Espadachines: {x1:.2f}")
    print(f"  Arqueros: {x2:.2f}")
    print(f"  Jinetes: {x3:.2f}")
    print(f"\n  💪 PODER TOTAL: {power_continuo:.2f}")
    
    # Verificar consumo
    comida_usada = 60*x1 + 80*x2 + 1400*x3
    madera_usada = 200*x1 + 104*x2 + 100*x3
    oro_usada = 70*x1 + 95*x2 + 230*x3
    
    print(f"\n  📊 CONSUMO DE RECURSOS:")
    print(f"    🌾 Comida: {comida_usada:.2f} / {recursos['comida']} ({comida_usada/recursos['comida']*100:.1f}%)")
    print(f"    🪵 Madera: {madera_usada:.2f} / {recursos['madera']} ({madera_usada/recursos['madera']*100:.1f}%)")
    print(f"    🪙 Oro: {oro_usada:.2f} / {recursos['oro']} ({oro_usada/recursos['oro']*100:.1f}%)")

# Ahora buscar la solución óptima entera
print(f"\n{'=' * 70}")
print("🎯 BÚSQUEDA DE SOLUCIÓN ÓPTIMA (UNIDADES ENTERAS):")
print("=" * 70)

best_power = 0
best_solution = None

# Búsqueda exhaustiva (práctico para este problema pequeño)
# Limites máximos teóricos para cada unidad
max_espadachin = min(
    recursos['comida'] // 60,
    recursos['madera'] // 200,
    recursos['oro'] // 70
)

max_arquero = min(
    recursos['comida'] // 80,
    recursos['madera'] // 104,
    recursos['oro'] // 95
)

max_jinete = min(
    recursos['comida'] // 1400,
    recursos['madera'] // 100,
    recursos['oro'] // 230
)

print(f"\nLímites máximos por unidad:")
print(f"  🗡️  Espadachines: {int(max_espadachin)}")
print(f"  🏹 Arqueros: {int(max_arquero)}")
print(f"  🐎 Jinetes: {int(max_jinete)}")

for e in range(int(max_espadachin) + 1):
    for a in range(int(max_arquero) + 1):
        for j in range(int(max_jinete) + 1):
            comida = 60*e + 80*a + 1400*j
            madera = 200*e + 104*a + 100*j
            oro = 70*e + 95*a + 230*j
            
            if comida <= recursos['comida'] and madera <= recursos['madera'] and oro <= recursos['oro']:
                poder = 70*e + 95*a + 230*j
                if poder > best_power:
                    best_power = poder
                    best_solution = (e, a, j, comida, madera, oro)

if best_solution:
    e, a, j, comida, madera, oro = best_solution
    
    print(f"\n✅ SOLUCIÓN ÓPTIMA ENCONTRADA:")
    print(f"\n  🗡️  Espadachines: {e}")
    print(f"  🏹 Arqueros: {a}")
    print(f"  🐎 Jinetes: {j}")
    print(f"\n  💪 PODER TOTAL: {best_power}")
    
    print(f"\n  📊 CONSUMO DE RECURSOS:")
    print(f"    🌾 Comida: {comida} / {recursos['comida']} (Restante: {recursos['comida'] - comida})")
    print(f"    🪵 Madera: {madera} / {recursos['madera']} (Restante: {recursos['madera'] - madera})")
    print(f"    🪙 Oro: {oro} / {recursos['oro']} (Restante: {recursos['oro'] - oro})")

print(f"\n{'=' * 70}")
