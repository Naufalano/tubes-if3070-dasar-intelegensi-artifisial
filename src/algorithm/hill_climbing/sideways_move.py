import copy
from bpp.objective_function import objective_function
from bpp.neighboring_state import get_all_neighbors

def hc_with_sideways_move(initial_state, capacity, max_sideways_limit, verbose=True):
    """
    Implementasi Hill Climbing with Sideways Move yang "sesuai kontrak".
    Memilih neighbor terbaik, boleh pindah ke cost yang sama (sideways).
    """
    if verbose:
        print("\n" + "="*50)
        print(f"🏔️ MEMULAI: HC with Sideways Move (Max: {max_sideways_limit})")
        print("="*50)

    # 1. Buat state awal
    current_state = copy.deepcopy(initial_state)
    current_cost = objective_function(current_state, capacity)
    
    # Simpan [cost]
    history_objective = [current_cost]
    
    iteration = 0
    sideways_moves_count = 0
    
    while True:
        iteration += 1
        # 2. Generate semua neighbors
        neighbors = get_all_neighbors(current_state)
        if not neighbors:
            if verbose: print(f"\nIterasi {iteration}: Tidak ada move. Berhenti.")
            break
            
        # 3. Cari neighbor terbaik
        best_neighbor = None
        # Penting: Inisialisasi ke 'inf' agar bisa menemukan neighbor
        # yang lebih baik, sama, ATAU lebih buruk
        best_neighbor_cost = float('inf') 
        
        for neighbor in neighbors:
            # Ganti 'hitung_biaya' dengan 'calculate_objective'
            neighbor_cost = objective_function(neighbor, capacity) 
            if neighbor_cost < best_neighbor_cost:
                best_neighbor_cost = neighbor_cost
                best_neighbor = neighbor
        
        # 4. Cek kondisi berhenti / pindah
        if best_neighbor_cost < current_cost:
            # Ditemukan state lebih baik (menanjak)
            current_state = best_neighbor
            current_cost = best_neighbor_cost
            
            history_objective.append(current_cost)
            sideways_moves_count = 0 # RESET!
            
            if verbose: 
                print(f"Iterasi {iteration}: Menanjak ke cost = {current_cost:.4f}")
        
        elif best_neighbor_cost == current_cost and sideways_moves_count < max_sideways_limit:
            # Ditemukan state sideways
            current_state = best_neighbor
            current_cost = best_neighbor_cost
            
            history_objective.append(current_cost)
            sideways_moves_count += 1
            
            if verbose: 
                print(f"Iterasi {iteration}: Sideways move ({sideways_moves_count}/{max_sideways_limit})")
        
        else:
            # Local optimum ATAU Batas sideways tercapai
            if verbose:
                print(f"\nIterasi {iteration}: Berhenti.")
                if best_neighbor_cost > current_cost:
                    print("Alasan: Local Optimum (semua neighbor lebih buruk).")
                else:
                    print(f"Alasan: Batas maximum sideways move ({max_sideways_limit}) tercapai.")
            break
    
    # 5. Kumpulkan hasil (sesuai kontrak 5-nilai)
    # HC tidak punya 'probabilitas' atau 'stuck_escapes'
    return current_state, current_cost, history_objective, [], 0