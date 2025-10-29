import json
import random

POPULATION_SIZE = 2
GENERATIONS = 3
MUTATION_RATE = 0.05

def decode(item, items, capacity):
    containers = [[]]
    current_weight = 0

    for gene in item:
        weight = items[gene]["ukuran"]
        if current_weight + weight <= capacity:
            containers[-1].append(gene)
            current_weight += weight
        else:
            containers.append([gene])
            current_weight = weight

    return containers

def fitness(individual, items, capacity):
    containers = decode(individual, items, capacity)
    total_containers = len(containers)

    penalty = 0
    for c in containers:
        total_weight = sum(items[i]["ukuran"] for i in c)
        if total_weight > capacity:
            penalty += (total_weight - capacity)

    return total_containers + penalty * 2

def selection(population, items, capacity):
    a, b = random.choice(population), random.choice(population)
    return a if fitness(a, items, capacity) < fitness(b, items, capacity) else b

def crossover(p1, p2):
    point = random.randint(1, len(p1)-1)
    child = p1[:point] + p2[point:]

    seen = set()
    fixed = []
    for g in child:
        if g not in seen:
            fixed.append(g)
            seen.add(g)

    for g in p1:
        if g not in seen:
            fixed.append(g)

    return fixed

def mutate(ind):
    if random.random() < MUTATION_RATE:
        i, j = random.sample(range(len(ind)), 2)
        ind[i], ind[j] = ind[j], ind[i]
    return ind

def genetic_algorithm(items, capacity):
    item_ids = list(range(len(items)))

    population = [random.sample(item_ids, len(item_ids)) for _ in range(POPULATION_SIZE)]

    for _ in range(GENERATIONS):
        population = sorted(population, key=lambda x: fitness(x, items, capacity))
        new_pop = population[:2]

        while len(new_pop) < POPULATION_SIZE:
            p1 = selection(population, items, capacity)
            p2 = selection(population, items, capacity)
            child = crossover(p1, p2)
            child = mutate(child)
            new_pop.append(child)

        population = new_pop

    best = min(population, key=lambda x: fitness(x, items, capacity))
    return decode(best, items, capacity)

# Main test
input_json = json.loads(input("Masukkan JSON:\n"))

weight = input_json["kapasitas_kontainer"]
items = input_json["barang"]

packing = genetic_algorithm(items, weight)

print("\n=== HASIL PACKING ===")
for i, container in enumerate(packing):
    total = sum(items[idx]["ukuran"] for idx in container)
    daftar_id = [items[idx]["id"] for idx in container]
    print(f"Kontainer {i+1} | Berat total: {total} | Isi: {daftar_id}")
