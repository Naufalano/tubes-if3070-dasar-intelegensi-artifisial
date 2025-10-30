import copy

from bpp.objective_function import *
from bpp.neighboring_state import *

def hc_with_sideways_move(initial_state, capacity, max_sideways_limit, verbose=True):
    """
    Implementasi Hill Climbing with Sideways Move.
    """
    if verbose:
        print("\n" + "="*50)
        print(f"MEMULAI: Hill Climbing with Sideways Move (Max Sideways: {max_sideways_limit})")
        print("="*50)

    current_state = copy.deepcopy(initial_state)
    current_cost = objective_function(current_state, capacity)
    history_objective = [current_cost]
    
    iteration = 0
    sideways_moves_count = 0
    
    while True:
        iteration += 1
        neighbors = get_all_neighbors(current_state)
        if not neighbors:
            if verbose: print(f"\nIterasi {iteration}: Tidak ada move. Berhenti.")
            break
            
        best_neighbor = None
        best_neighbor_cost = float('inf') 
        
        for neighbor in neighbors:
            neighbor_cost = objective_function(neighbor, capacity) 
            if neighbor_cost < best_neighbor_cost:
                best_neighbor_cost = neighbor_cost
                best_neighbor = neighbor
        
        if best_neighbor_cost < current_cost:
            current_state = best_neighbor
            current_cost = best_neighbor_cost
            
            history_objective.append(current_cost)
            sideways_moves_count = 0
            
            if verbose: 
                print(f"Iterasi {iteration}: Menanjak ke cost = {current_cost:.4f}")
        
        elif best_neighbor_cost == current_cost and sideways_moves_count < max_sideways_limit:
            current_state = best_neighbor
            current_cost = best_neighbor_cost
            
            history_objective.append(current_cost)
            sideways_moves_count += 1
            
            if verbose: 
                print(f"Iterasi {iteration}: Sideways move ({sideways_moves_count}/{max_sideways_limit})")
        
        else:
            if verbose:
                print(f"\nIterasi {iteration}: Berhenti.")
                if best_neighbor_cost > current_cost:
                    print("Alasan: Local Optimum (semua neighbor lebih buruk).")
                else:
                    print(f"Alasan: Batas maximum sideways move ({max_sideways_limit}) tercapai.")
            break
    
    return current_state, current_cost, history_objective, [], 0