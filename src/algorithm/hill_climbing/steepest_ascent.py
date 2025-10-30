import copy

from bpp.objective_function import *
from bpp.neighboring_state import *

def steepest_ascent_hill_climbing(initial_state, capacity, verbose=True):
    """
    Implementasi Steepest Ascent Hill-Climbing.
    """
    if verbose:
        print("\n" + "="*50)
        print(f"MEMULAI: Steepest Ascent Hill Climbing")
        print("="*50)
    
    current_state = copy.deepcopy(initial_state)
    current_cost = objective_function(current_state, capacity)
    
    history_objective = [current_cost]
    iteration = 0
    
    while True:
        iteration += 1
        
        neighbors = get_all_neighbors(current_state)
        
        if not neighbors:
            if verbose:
                print(f"Iterasi {iteration}: Tidak ada move yang bisa dilakukan. Berhenti.")
            break
            
        best_neighbor = None
        best_neighbor_cost = current_cost
        
        for neighbor in neighbors:
            neighbor_cost = objective_function(neighbor, capacity)
            if neighbor_cost < best_neighbor_cost:
                best_neighbor_cost = neighbor_cost
                best_neighbor = neighbor
                
        if best_neighbor is None or best_neighbor_cost >= current_cost:
            if verbose:
                print(f"\nIterasi {iteration}: Optima lokal dicapai.")
            break
            
        current_state = best_neighbor
        current_cost = best_neighbor_cost
        history_objective.append(current_cost)
        
        if verbose:
            print(f"Iterasi {iteration}: Ditemukan neighbor lebih baik. Cost = {current_cost:.4f}")

    return current_state, current_cost, history_objective, [], 0