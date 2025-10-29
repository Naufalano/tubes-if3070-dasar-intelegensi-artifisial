# src/algorithm/genetic_algorithm/genetic_algorithm.py
import random
import copy

from bpp.objective_function import objective_function

# --- Parameter Konfigurasi GA ---
POPULATION_SIZE = 10
GENERATIONS = 50 
MUTATION_RATE = 0.2
ELITISM_COUNT = 2

# --- 1. Fungsi Inti GA (Implementasi "Direct") ---

def decode_direct(chromosome, items):
    """
    Mengubah kromosom 'direct mapping' menjadi state yang bisa dibaca.
    Kromosom: [0, 2, 0, 1] (Barang 0 di K.0, Barang 1 di K.2, ...)
    State: [[item0, item2], [item3], [item1]]
    """
    num_containers = len(items) # Asumsi kasus terburuk
    containers = [[] for _ in range(num_containers)]
    
    for item_index, container_index in enumerate(chromosome):
        # Pastikan indeks kontainer valid
        if 0 <= container_index < num_containers:
            item_dict = items[item_index]
            containers[container_index].append(item_dict)
            
    # Bersihkan kontainer kosong
    state = [c for c in containers if c]
    return state

def fitness_direct(chromosome, items, capacity):
    """
    FUNGSI KUNCI: Langsung menilai kromosom menggunakan objective_function.
    Tidak ada heuristik 'Next Fit'.
    """
    # 1. Ubah kromosom [0, 2, 0] menjadi state [[item0, item2], [], [item1]]
    state = decode_direct(chromosome, items)
    
    # 2. Gunakan fungsi objektif yang sama dengan HC dan SA!
    #    Ini akan memberikan penalti BESAR pada solusi acak awal.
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

# --- 2. Fungsi Crossover dan Mutate (BARU) ---

def crossover_direct(p1, p2):
    """
    Menulis ulang: One-Point Crossover
    Kromosom adalah daftar pemetaan, bukan permutasi.
    p1 = [0, 0, 1, 1]
    p2 = [2, 2, 0, 0]
    point = 2
    Anak = [0, 0, 0, 0]
    """
    point = random.randint(1, len(p1) - 1)
    child = p1[:point] + p2[point:]
    return child

def mutate_direct(individual, max_container_index):
    """
    Menulis ulang: Random Resetting Mutation
    Mengubah satu gen (barang) ke kontainer acak baru.
    """
    if random.random() < MUTATION_RATE:
        # Pilih gen (barang) acak untuk dimutasi
        gene_index = random.randrange(len(individual))
        
        # Beri nilai kontainer acak yang baru
        new_container_value = random.randint(0, max_container_index)
        individual[gene_index] = new_container_value
        
    return individual

# --- 3. Fungsi Kontrak Utama ---

def genetic_algorithm(items, capacity, verbose=True):
    """
    Algoritma utama Genetic Algorithm "Direct" (Non-Curang).
    Memenuhi kontrak 6 nilai return yang sama.
    """
    num_items = len(items)
    # Setiap barang bisa masuk ke kontainernya sendiri (kasus terburuk)
    max_container_index = num_items - 1
    
    # --- Pelacak Metrik ---
    history_objective = []

    # 1. Buat Populasi Awal (BENAR-BENAR ACAK)
    # Ini akan menghasilkan solusi yang buruk & tidak valid, sama seperti HC
    population = []
    for _ in range(POPULATION_SIZE):
        chromosome = [random.randint(0, max_container_index) for _ in range(num_items)]
        population.append(chromosome)

    # 2. Temukan & Simpan State Awal Terbaik (GENERASI 0)
    population_sorted = sorted(population, key=lambda ind: fitness_direct(ind, items, capacity))
    initial_best_chromosome = population_sorted[0]
    initial_best_state = decode_direct(initial_best_chromosome, items)
    
    # 3. Loop Generasi
    for gen in range(GENERATIONS):
        # Evaluasi dan Urutkan
        population = sorted(population, key=lambda ind: fitness_direct(ind, items, capacity))
        
        best_score_this_gen = fitness_direct(population[0], items, capacity)
        history_objective.append(best_score_this_gen)
        
        if verbose and gen % 10 == 0:
            print(f"Generasi {gen}: Skor Terbaik = {best_score_this_gen:.4f}")

        # 4. Buat Generasi Baru
        new_pop = []
        
        # Elitism
        new_pop.extend(population[:ELITISM_COUNT])

        # Crossover & Mutasi
        while len(new_pop) < POPULATION_SIZE:
            p1 = selection(population, items, capacity)
            p2 = selection(population, items, capacity)
            
            child = crossover_direct(p1, p2)
            child = mutate_direct(child, max_container_index)
            
            new_pop.append(child)

        population = new_pop

    # 5. Dapatkan Hasil Akhir
    population = sorted(population, key=lambda ind: fitness_direct(ind, items, capacity))
    final_best_chromosome = population[0]
    
    final_best_state = decode_direct(final_best_chromosome, items)
    final_best_score = objective_function(final_best_state, capacity)
    
    # 6. Kembalikan 6 nilai sesuai kontrak
    return initial_best_state, final_best_state, final_best_score, history_objective, [], 0