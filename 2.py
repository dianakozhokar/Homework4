import itertools

# Словник міст та їх індекси
cities = {
    0: "Чернівці",
    1: "Сучава",
    2: "Хотин"
}

# Відстані між містами матрицею
distances = [
    [0, 50, 20],  # Чернівці
    [50, 0, 15],  # Сучава
    [20, 15, 0]  # Хотин
]

city_indices = [1, 2]  # залишаються міста після Чернівців
all_routes = list(itertools.permutations(city_indices))

shortest_distance = None
shortest_route = None

print("=== Всі можливі маршрути ===")
for route in all_routes:
    full_route = (0,) + route + (0,)  # початок і кінець в Чернівцях
    distance = 0
    print("\nМаршрут:", " -> ".join(cities[i] for i in full_route))
    for i in range(len(full_route) - 1):
        d = distances[full_route[i]][full_route[i + 1]]
        distance += d
        print(f"{cities[full_route[i]]} -> {cities[full_route[i + 1]]} = {d} км")
    print("Загальна відстань:", distance, "км")

    if shortest_distance is None or distance < shortest_distance:
        shortest_distance = distance
        shortest_route = full_route

print("\n=== Найкоротший маршрут ===")
print(" -> ".join(cities[i] for i in shortest_route))
print("Загальна відстань:", shortest_distance, "км")
