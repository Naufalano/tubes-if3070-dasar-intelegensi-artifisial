import json
import random
import time

from bpp.objective_function import objective_function

first_gen = 10
generation = 50
mutation_rate = 0.3

def contain(itemlist, items):
    cont_count = len(items)
    containers = [[] for i in range(cont_count)]

    for barang, kontainer in enumerate(itemlist):
        if kontainer >= cont_count:
            kontainer = kontainer % cont_count
        item = items[barang]
        containers[kontainer].append(item)

    result = [i for i in containers if i]
    return result

def fitness(itemlist, items, cap):
    containers = contain(itemlist, items)

    penalty_over_capacity = 0
    density_reward = 0
    used_containers = 0
    
    for container in containers:
        if not container:
            continue
        
        used_containers += 1
        current_size = sum(i['ukuran'] for i in container)
        
        if current_size > cap:
            penalty_over_capacity += (current_size - cap)
        
        fullness_ratio = current_size / cap
        density_reward += fullness_ratio ** 2

    total_score = (used_containers) + (penalty_over_capacity * 1000.0) - (density_reward * 0.01)
                  
    return total_score

def selection(gen, items, cap):
    fitness_values = [fitness(ind, items, cap) for ind in gen]
    max_fit = max(fitness_values)
    inverted_fitness = [max_fit - (f + 1e-9) for f in fitness_values] 
    
    total_fit = sum(inverted_fitness)
    probabilities = [fit / total_fit for fit in inverted_fitness]
    
    r = random.random()
    cumulative = 0
    for i, ind in enumerate(gen):
        cumulative += probabilities[i]
        if r <= cumulative:
            return ind

    return population[-1]

def crossover(dad, mom):
    limit = random.randint(1, len(dad) - 1)
    child = dad[:limit] + mom[limit:]
    child = [gene % len(dad) for gene in child]
    return child

def mutate(i):
    if random.random() < mutation_rate:
        a, b = random.sample(range(len(i)), 2)
        i[a], i[b] = i[b], i[a]
    i = [gene % len(i) for gene in i]
    return i

def genetic(items, cap):
    item_ids = len(items)
    cont_count = item_ids - 1
    history = []
    population = []

    for i in range(first_gen):
        something = [random.randint(0, cont_count) for um in range(item_ids)]
        population.append(something)

    population = sorted(population, key=lambda x: fitness(x, items, cap))
    best_predecessor = population[0]
    best_pred_state = contain(best_predecessor, items)

    start = time.time()
    for a in range(generation):
        population = sorted(population, key=lambda x: fitness(x, items, cap))
        new_gen = population[:2]

        best_fit = fitness(population[0], items, cap)
        best_containers = len(contain(population[0], items))
        history.append(best_fit)

        if a == 0 or a == 4 or a % 10 == 9:
            print(f"Generasi {a+1}: Fitness terbaik = {best_fit:.4f}, Kontainer = {best_containers}")

        while len(new_gen) < first_gen:
            dad = selection(population, items, cap)
            mom = selection(population, items, cap)
            child = crossover(dad, mom)
            child = mutate(child)
            new_gen.append(child)

        population = new_gen
    end = time.time()

    best = min(population, key=lambda x: fitness(x, items, cap))
    fit_score = fitness(best, items, cap)
    final = contain(best, items)

    return best_pred_state, final, fit_score, history