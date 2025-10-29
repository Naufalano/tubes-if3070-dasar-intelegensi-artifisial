import copy
import time

from bpp.objective_function import objective_function
from bpp.neighboring_state import get_all_neighbors

def steepest_ascent_hill_climbing(initial_state, capacity, verbose=True):
    """
    Implementasi Steepest Ascent Hill-Climbing yang "sesuai kontrak".
    """
    if verbose:
        print("Memulai Steepest Ascent Hill-Climbing...")
    
    # 1. Inisialisasi
    current_state = copy.deepcopy(initial_state)
    current_cost = objective_function(current_state, capacity)
    
    history_objective = [current_cost]
    iteration = 0
    
    while True:
        iteration += 1
        
        # 2. Generate SEMUA neighbors
        neighbors = get_all_neighbors(current_state)
        
        if not neighbors:
            if verbose:
                print(f"Iterasi {iteration}: Tidak ada move yang bisa dilakukan. Berhenti.")
            break
            
        # 3. Cari neighbor terbaik (biaya terendah)
        best_neighbor = None
        best_neighbor_cost = current_cost
        
        for neighbor in neighbors:
            neighbor_cost = objective_function(neighbor, capacity)
            if neighbor_cost < best_neighbor_cost:
                best_neighbor_cost = neighbor_cost
                best_neighbor = neighbor
                
        # 4. Cek kondisi berhenti
        if best_neighbor is None or best_neighbor_cost >= current_cost:
            if verbose:
                print(f"\nIterasi {iteration}: Optima lokal dicapai.")
            break
            
        # 5. Lanjut ke state terbaik
        current_state = best_neighbor
        current_cost = best_neighbor_cost
        history_objective.append(current_cost)
        
        if verbose:
            print(f"Iterasi {iteration}: Ditemukan neighbor lebih baik. Cost = {current_cost:.4f}")

    # 6. Kembalikan 5 nilai sesuai kontrak
    return current_state, current_cost, history_objective, [], 0