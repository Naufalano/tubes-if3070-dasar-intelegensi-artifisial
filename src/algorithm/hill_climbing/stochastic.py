import copy
import random

from bpp.objective_function import *
from bpp.neighboring_state import *

def hc_stochastic(initial_state, capacity, verbose=True):
    """
    Implementasi Stochastic Hill-Climbing.
    """
    if verbose:
        print("\n" + "="*50)
        print("MEMULAI: Stochastic Hill Climbing")
        print("="*50)

    current_state = copy.deepcopy(initial_state)
    current_cost = objective_function(current_state, capacity)
    
    history_objective = [current_cost]
    iteration = 0
    
    while True:
        iteration += 1
        neighbors = get_all_neighbors(current_state)
        if not neighbors:
            if verbose: print(f"\nIterasi {iteration}: Tidak ada move. Berhenti.")
            break
            
        better_neighbors = []
        for neighbor in neighbors:
            neighbor_cost = objective_function(neighbor, capacity)
            if neighbor_cost < current_cost:
                better_neighbors.append((neighbor, neighbor_cost))
                
        if not better_neighbors:
            if verbose: 
                print(f"\nIterasi {iteration}: Tidak ada neighbor lebih baik. Local Optimum.")
            break
        
        chosen_neighbor, chosen_cost = random.choice(better_neighbors)
        
        current_state = chosen_neighbor
        current_cost = chosen_cost
        
        history_objective.append(current_cost)
        
        if verbose:
            print(f"Iterasi {iteration}: Pindah (stochastic) ke cost = {current_cost:.4f}")
    
    return current_state, current_cost, history_objective, [], 0