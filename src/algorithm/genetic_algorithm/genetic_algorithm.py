import random
import copy

# Impor dari modul bpp, relatif terhadap folder 'src'
from bpp.objective_function import objective_function

# --- Parameter Konfigurasi GA ---
# Anda bisa mengubah ini untuk eksperimen
POPULATION_SIZE = 10
GENERATIONS = 10
MUTATION_RATE = 0.1
ELITISM_COUNT = 0
# --- Fungsi Inti GA (Diambil dari kode Anda) ---

def decode(individual_indices, items, capacity):
    """
    Mengubah kromosom (urutan indeks barang) menjadi solusi pengepakan
    menggunakan heuristik "Next Fit".
    """
    containers = [[]]
    current_weight = 0

    for gene in individual_indices:
        weight = items[gene]["ukuran"]
        
        if current_weight + weight <= capacity:
            containers[-1].append(gene)
            current_weight += weight
        else:
            containers.append([gene])
            current_weight = weight

    return containers

def fitness(individual, items, capacity):
    """
    FUNGSI KUNCI: Menghitung skor fitness menggunakan objective_function bersama.
    """
    packing_indices = decode(individual, items, capacity)
    state = []
    for container_indices in packing_indices:
        container_items = [items[i] for i in container_indices]
        state.append(container_items)
        
    return objective_function(state, capacity)

def selection(population, items, capacity):
    fitness_values = [fitness(ind, items, capacity) for ind in population]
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

"""
def selection(population, items, capacity):
    Tournament Selection (ukuran turnamen = 2)
    a = random.choice(population)
    b = random.choice(population)
    
    fit_a = fitness(a, items, capacity)
    fit_b = fitness(b, items, capacity)
    
    return a if fit_a < fit_b else b
"""

def crossover(p1, p2):
    """
    One-Point Crossover yang dimodifikasi untuk permutasi.
    """
    point = random.randint(1, len(p1) - 1)
    child = p1[:point]
    
    for gene in p2:
        if gene not in child:
            child.append(gene)
            
    return child

def mutate(individual):
    """
    Swap Mutation
    """
    if random.random() < MUTATION_RATE:
        i, j = random.sample(range(len(individual)), 2)
        individual[i], individual[j] = individual[j], individual[i]
    return individual


def genetic_algorithm(items, capacity, verbose=True):
    """
    Algoritma utama Genetic Algorithm yang "sesuai kontrak".
    Tidak membutuhkan initial_state, karena ia membuat populasinya sendiri.
    """
    item_indices = list(range(len(items)))
    
    history_objective = []

    population = [random.sample(item_indices, len(item_indices)) for _ in range(POPULATION_SIZE)]

    population_sorted = sorted(population, key=lambda ind: fitness(ind, items, capacity))
    initial_best_chromosome = population_sorted[0]

    initial_best_packing_indices = decode(initial_best_chromosome, items, capacity)
    initial_best_state = []
    for container_indices in initial_best_packing_indices:
        initial_best_state.append([items[i] for i in container_indices])
    
    for gen in range(GENERATIONS):
        population = sorted(population, key=lambda ind: fitness(ind, items, capacity))
        best_score_this_gen = fitness(population[0], items, capacity)
        history_objective.append(best_score_this_gen)
        
        if verbose and gen % 2 == 0:
            print(f"Generasi {gen}: Skor Terbaik = {best_score_this_gen:.4f}")

        new_pop = []
        
        new_pop.extend(population[:ELITISM_COUNT])

        while len(new_pop) < POPULATION_SIZE:
            p1 = selection(population, items, capacity)
            p2 = selection(population, items, capacity)
            child = crossover(p1, p2)
            child = mutate(child)
            new_pop.append(child)

        population = new_pop

    population = sorted(population, key=lambda ind: fitness(ind, items, capacity))
    best_chromosome = population[0]
    
    best_packing_indices = decode(best_chromosome, items, capacity)
    best_state = []
    for container_indices in best_packing_indices:
        container_items = [items[i] for i in container_indices]
        best_state.append(container_items)
        
    best_score = objective_function(best_state, capacity)
    
    return initial_best_state, best_state, best_score, history_objective, [], 0