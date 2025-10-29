import time
import copy
from bpp.initial_state import generate_initial_state_random
from algorithm.hill_climbing.steepest_ascent import steepest_ascent_hill_climbing

def _run_steepest_ascent_internal(initial_state, capacity):
    """
    Wrapper ini memanggil fungsi 'kontrak' 5-nilai kita dan mengubah
    outputnya menjadi 'dict' yang bisa dibaca oleh Random Restart.
    """
    state, score, history, _, _ = steepest_ascent_hill_climbing(
        initial_state, capacity, verbose=False
    )
    
    return {
        "nilai_obj_akhir": score,
        "banyak_iterasi_berhenti": len(history),
        "state_akhir": state,
        "state_awal": initial_state,
        "cost_history_data": history
    }

def hc_random_restart(items, capacity, max_restarts, verbose=True):
    """
    Implementasi Random Restart Hill Climbing.
    """
    if verbose:
        print("\n" + "="*50)
        print(f"🏔️ MEMULAI: Random Restart HC (Restarts: {max_restarts})")
        print("="*50)
    
    start_time = time.time()
    
    best_overall_state = None
    best_overall_cost = float('inf')
    best_state_awal = None
    best_cost_history = []
    
    iterasi_per_restart_list = []
    
    for i in range(max_restarts + 1):
        if verbose:
            print(f"\n--- Menjalankan Run {i}/{max_restarts} ---")
        
        state_awal_run = generate_initial_state_random(items, capacity)
        
        hasil_run = _run_steepest_ascent_internal(
            state_awal_run, 
            capacity
        )
        
        local_cost = hasil_run["nilai_obj_akhir"]
        iterasi_run = hasil_run["banyak_iterasi_berhenti"]
        
        if verbose:
            print(f"Run {i} selesai: Cost = {local_cost:.4f}, Iterasi = {iterasi_run}")
        
        iterasi_per_restart_list.append(iterasi_run)
        
        if local_cost < best_overall_cost:
            best_overall_cost = local_cost
            best_overall_state = hasil_run["state_akhir"]
            best_state_awal = hasil_run["state_awal"] 
            best_cost_history = hasil_run["cost_history_data"] 
            if verbose:
                print(f"*** DITEMUKAN GLOBAL BEST BARU: {best_overall_cost:.4f} ***")
            
    end_time = time.time()
    
    hasil = {
        "algoritma": "Random Restart Hill-Climbing",
        "parameter_max_restarts": max_restarts,
        "nilai_obj_akhir": best_overall_cost,
        "durasi_detik": end_time - start_time,
        "banyak_restart": max_restarts,
        "banyak_iterasi_per_restart": iterasi_per_restart_list, 
        "state_awal_terbaik": best_state_awal, 
        "state_akhir": best_overall_state, 
        "cost_history_terbaik": best_cost_history 
    }
    return hasil