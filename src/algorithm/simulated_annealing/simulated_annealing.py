import copy
import random
import math

from bpp.objective_function import objective_function
from bpp.neighboring_state import get_random_neighbor

INITIAL_TEMPERATURE = 1000.0  
COOLING_RATE = 0.99
MIN_TEMPERATURE = 0.1       
MAX_ITERATIONS = 10000
SEED = 42

def simulated_annealing(initial_state, capacity, verbose=True):
    """
    Algoritma utama Simulated Annealing.
    Menerima daftar barang dan kapasitas,
    Mengembalikan state terbaik dan skor terbaik.
    """
    current_state = copy.deepcopy(initial_state)
    current_score = objective_function(current_state, capacity)
    
    best_state = copy.deepcopy(current_state)
    best_score = current_score

    history = [best_score]
    history_probability = []
    stuck_escapes = 0 
    
    temperature = INITIAL_TEMPERATURE
    
    iteration = 0
    while temperature > MIN_TEMPERATURE:
        iteration += 1
        neighbor_state = get_random_neighbor(current_state, capacity)
        neighbor_score = objective_function(neighbor_state, capacity)
        delta_score = neighbor_score - current_score
        
        if delta_score < 0:
            current_state = neighbor_state
            current_score = neighbor_score

            if current_score < best_score:
                best_state = copy.deepcopy(current_state)
                best_score = current_score
            
        else:
            probability = math.exp(-delta_score / temperature)
            history_probability.append((iteration, probability))
            
            if random.random() < probability:
                current_state = neighbor_state
                current_score = neighbor_score
                stuck_escapes += 1
        
        if iteration % 100 == 0:
            history.append(best_score)
            if verbose:
                print(f"Iterasi {iteration}: Suhu = {temperature:.2f}, "
                      f"Skor Terbaik = {best_score:.4f}, "
                      f"Kontainer = {len([c for c in best_state if c])}")
        temperature *= COOLING_RATE

    return best_state, best_score, history, history_probability, stuck_escapes

def simulated_annealings(initial_state, capacity, verbose=True):
    """
    Algoritma utama Simulated Annealing untuk optimasi (minimization).
    
    Parameter:
    - initial_state: state awal (list kontainer atau konfigurasi awal)
    - capacity: batas kapasitas tiap kontainer (parameter problem BPP)
    - verbose: jika True, menampilkan progres tiap 100 iterasi
    
    Return:
    - best_state: konfigurasi terbaik yang ditemukan
    - best_score: skor terbaik (nilai fungsi objektif terkecil)
    - history: daftar perkembangan skor terbaik sepanjang iterasi
    - history_probability: daftar probabilitas penerimaan langkah buruk
    - stuck_escapes: jumlah kali keluar dari jebakan lokal minima
    """

    # Inisialisasi random seed untuk reproducibility
    random.seed(SEED)

    # Inisialisasi state awal dan skor
    current_state = copy.deepcopy(initial_state)
    current_score = objective_function(current_state, capacity)

    best_state = copy.deepcopy(current_state)
    best_score = current_score

    # Logging variabel
    history = [best_score]
    history_probability = []
    stuck_escapes = 0

    temperature = INITIAL_TEMPERATURE
    iteration = 0

    # --- Loop utama SA ---
    while temperature > MIN_TEMPERATURE and iteration < MAX_ITERATIONS:
        iteration += 1

        # Dapatkan state tetangga secara acak
        neighbor_state = get_random_neighbor(current_state, capacity)
        neighbor_score = objective_function(neighbor_state, capacity)

        # Hitung perubahan skor (delta)
        delta_score = neighbor_score - current_score

        # Jika tetangga lebih baik (lebih kecil → karena minimization)
        if delta_score < 0:
            current_state = neighbor_state
            current_score = neighbor_score

            # Update solusi terbaik global
            if current_score < best_score:
                best_state = copy.deepcopy(current_state)
                best_score = current_score

        # Jika tetangga lebih buruk, terima dengan probabilitas tertentu
        else:
            probability = math.exp(-delta_score / temperature)
            history_probability.append(probability)

            if random.random() < probability:
                current_state = neighbor_state
                current_score = neighbor_score
                stuck_escapes += 1

        # Catat histori skor (setiap iterasi untuk analisis lebih halus)
        history.append(best_score)

        # Logging progres tiap 100 iterasi
        if verbose and iteration % 100 == 0:
            print(
                f"Iterasi {iteration}: "
                f"Suhu = {temperature:.2f}, "
                f"Skor Terbaik = {best_score:.4f}, "
                f"Kontainer = {len([c for c in best_state if c])}, "
                f"Escapes = {stuck_escapes}"
            )

        # Turunkan suhu (cooling)
        temperature *= COOLING_RATE

    # --- Akhiri dan kembalikan hasil ---
    if verbose:
        print("\n=== Simulated Annealing Selesai ===")
        print(f"Total Iterasi: {iteration}")
        print(f"Best Score: {best_score:.4f}")
        print(f"Total Escapes: {stuck_escapes}\n")

    return best_state, best_score, history, history_probability, stuck_escapes