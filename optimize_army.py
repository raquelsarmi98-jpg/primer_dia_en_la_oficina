"""
🎖️ OPTIMIZADOR DE EJÉRCITO - Maximizar Poder
Calcula la combinación óptima de unidades para maximizar el poder total
"""

print("=" * 80)
print("🎖️ OPTIMIZADOR DE EJÉRCITO - MAXIMIZE PODER")
print("=" * 80)

# Definición de unidades
print("\n📋 UNIDADES MILITARES DISPONIBLES:")
print("-" * 80)

unidades = {
    'Espadachín': {'comida': 60, 'madera': 200, 'oro': 70, 'poder': 70},
    'Arquero': {'comida': 80, 'madera': 104, 'oro': 95, 'poder': 95},
    'Jinete': {'comida': 1400, 'madera': 100, 'oro': 230, 'poder': 230}
}

for nombre, stats in unidades.items():
    print(f"\n{nombre}:")
    print(f"  🌾 Comida: {stats['comida']:>4} | 🪵 Madera: {stats['madera']:>3} | 🪙 Oro: {stats['oro']:>3} | 💪 Poder: {stats['poder']}")

# Recursos disponibles
recursos = {'comida': 1200, 'madera': 800, 'oro': 600}

print(f"\n📦 RECURSOS DISPONIBLES:")
print("-" * 80)
print(f"  🌾 Comida: {recursos['comida']}")
print(f"  🪵 Madera: {recursos['madera']}")
print(f"  🪙 Oro: {recursos['oro']}")

# Búsqueda exhaustiva para encontrar la solución óptima
print(f"\n🔍 BUSCANDO SOLUCIÓN ÓPTIMA...")
print("-" * 80)

best_power = 0
best_solution = None

# Calcular máximos teóricos para cada unidad
max_espadachin = min(recursos['comida'] // 60, recursos['madera'] // 200, recursos['oro'] // 70)
max_arquero = min(recursos['comida'] // 80, recursos['madera'] // 104, recursos['oro'] // 95)
max_jinete = min(recursos['comida'] // 1400, recursos['madera'] // 100, recursos['oro'] // 230)

print(f"Límites máximos teóricos:")
print(f"  🗡️  Espadachín: {int(max_espadachin)}")
print(f"  🏹 Arquero: {int(max_arquero)}")
print(f"  🐎 Jinete: {int(max_jinete)}")

# Búsqueda exhaustiva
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

# Mostrar resultado
print(f"\n✅ SOLUCIÓN ÓPTIMA ENCONTRADA")
print("=" * 80)

if best_solution:
    e, a, j, comida, madera, oro = best_solution
    
    print(f"\n🎖️ COMPOSICIÓN DEL EJÉRCITO:")
    print(f"  🗡️  Espadachines: {e}")
    print(f"  🏹 Arqueros: {a}")
    print(f"  🐎 Jinetes: {j}")
    
    print(f"\n💪 PODER TOTAL: {int(best_power)}")
    
    print(f"\n📊 CONSUMO DE RECURSOS:")
    print(f"  🌾 Comida: {comida:>4} / {recursos['comida']} (Restante: {recursos['comida'] - comida})")
    print(f"  🪵 Madera: {madera:>4} / {recursos['madera']} (Restante: {recursos['madera'] - madera})")
    print(f"  🪙 Oro:   {oro:>4} / {recursos['oro']} (Restante: {recursos['oro'] - oro})")
    
    print(f"\n📈 DESGLOSE DE PODER POR TIPO:")
    print(f"  🗡️  Espadachines: {e} × 70 = {e * 70}")
    print(f"  🏹 Arqueros: {a} × 95 = {a * 95}")
    print(f"  🐎 Jinetes: {j} × 230 = {j * 230}")
    
    # Eficiencia
    print(f"\n⚡ EFICIENCIA (Poder por Recurso):")
    total_recursos_usado = comida + madera + oro
    if total_recursos_usado > 0:
        eficiencia = best_power / total_recursos_usado
        print(f"  Poder promedio por unidad de recurso: {eficiencia:.3f}")

print("\n" + "=" * 80)
