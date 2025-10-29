import copy
import random

from bpp.objective_function import objective_function
from bpp.neighboring_state import get_all_neighbors

def hc_stochastic(initial_state, capacity, verbose=True):
    """
    Implementasi Stochastic Hill-Climbing yang "sesuai kontrak".
    Memilih secara acak dari SEMUA neighbor yang lebih baik.
    """
    if verbose:
        print("\n" + "="*50)
        print("🏔️ MEMULAI: Stochastic Hill-Climbing (HC)")
        print("="*50)

    # 1. Buat state awal
    current_state = copy.deepcopy(initial_state)
    current_cost = objective_function(current_state, capacity)
    
    history_objective = [current_cost]
    iteration = 0
    
    while True:
        iteration += 1
        # 2. Generate semua neighbors
        neighbors = get_all_neighbors(current_state)
        if not neighbors:
            if verbose: print(f"\nIterasi {iteration}: Tidak ada move. Berhenti.")
            break
            
        # 3. Kumpulkan *semua* neighbor yang lebih baik
        better_neighbors = []
        for neighbor in neighbors:
            neighbor_cost = objective_function(neighbor, capacity)
            if neighbor_cost < current_cost:
                better_neighbors.append((neighbor, neighbor_cost))
                
        # 4. Cek kondisi berhenti
        if not better_neighbors:
            if verbose: 
                print(f"\nIterasi {iteration}: Tidak ada neighbor lebih baik. Local Optimum.")
            break
        
        # 5. Pilih satu neighbor secara ACAK dari yang lebih baik
        chosen_neighbor, chosen_cost = random.choice(better_neighbors)
        
        current_state = chosen_neighbor
        current_cost = chosen_cost
        
        history_objective.append(current_cost)
        
        if verbose:
            print(f"Iterasi {iteration}: Pindah (stochastic) ke cost = {current_cost:.4f}")
    
    # 6. Kumpulkan hasil (sesuai kontrak 5-nilai)
    return current_state, current_cost, history_objective, [], 0