import random

from bpp.objective_function import *

# --- Parameter Konfigurasi GA ---
POPULATION_SIZE = 10
GENERATIONS = 50 
MUTATION_RATE = 0.2
ELITISM_COUNT = 2

# --- 1. Fungsi Inti GA (Implementasi "Direct") ---

def decode_direct(chromosome, items):
    """
    Mengubah kromosom/gen menjadi state yang bisa dibaca.
    Kromosom: [0, 2, 0, 1] (Barang 0 di Kontainer 0, Barang 1 di Kontainer 2, dst.)
    State: [[item2, item0], [item3], [item1]]
    """
    num_containers = len(items)
    containers = [[] for _ in range(num_containers)]
    
    for item_index, container_index in enumerate(chromosome):
        if 0 <= container_index < num_containers:
            item_dict = items[item_index]
            containers[container_index].append(item_dict)
            
    state = [c for c in containers if c]
    return state

def fitness_direct(chromosome, items, capacity):
    """
    Menilai kromosom menggunakan objective_function.
    """
    state = decode_direct(chromosome, items)
    return objective_function(state, capacity)

def selection(population, items, capacity):
    fitness_values = [fitness_direct(ind, items, capacity) for ind in population]
    max_fit = max(fitness_values)
    inverted_fitness = [max_fit - (f + 1e-9) for f in fitness_values] 
    
    total_fit = sum(inverted_fitness)
    probabilities = [fit / total_fit for fit in inverted_fitness]
    
    r = random.random()
    cumulative = 0
    for i, ind in enumerate(population):
        cumulative += probabilities[i]
        if r <= cumulative:
            return ind

    return population[-1]

def crossover_direct(p1, p2):
    point = random.randint(1, len(p1) - 1)
    child = p1[:point] + p2[point:]
    return child

def mutate_direct(individual, max_container_index):
    if random.random() < MUTATION_RATE:
        gene_index = random.randrange(len(individual))
        
        new_container_value = random.randint(0, max_container_index)
        individual[gene_index] = new_container_value
        
    return individual


def genetic_algorithm(items, capacity, verbose=True):
    num_items = len(items)
    max_container_index = num_items - 1
    
    history_objective = []

    population = []
    for _ in range(POPULATION_SIZE):
        chromosome = [random.randint(0, max_container_index) for _ in range(num_items)]
        population.append(chromosome)

    population_sorted = sorted(population, key=lambda ind: fitness_direct(ind, items, capacity))
    initial_best_chromosome = population_sorted[0]
    initial_best_state = decode_direct(initial_best_chromosome, items)
    
    for gen in range(GENERATIONS):
        population = sorted(population, key=lambda ind: fitness_direct(ind, items, capacity))
        
        best_score_this_gen = fitness_direct(population[0], items, capacity)
        history_objective.append(best_score_this_gen)
        
        if verbose and gen % 10 == 0:
            print(f"Generasi {gen}: Skor Terbaik = {best_score_this_gen:.4f}")

        new_pop = []
        
        new_pop.extend(population[:ELITISM_COUNT])

        while len(new_pop) < POPULATION_SIZE:
            p1 = selection(population, items, capacity)
            p2 = selection(population, items, capacity)
            
            child = crossover_direct(p1, p2)
            child = mutate_direct(child, max_container_index)
            
            new_pop.append(child)

        population = new_pop

    population = sorted(population, key=lambda ind: fitness_direct(ind, items, capacity))
    final_best_chromosome = population[0]
    
    final_best_state = decode_direct(final_best_chromosome, items)
    final_best_score = objective_function(final_best_state, capacity)
    
    return initial_best_state, final_best_state, final_best_score, history_objective, [], 0