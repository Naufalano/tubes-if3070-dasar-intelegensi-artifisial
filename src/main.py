import json
import argparse
import sys
import time
import numpy as np
import matplotlib.pyplot as plt

from algorithm.simulated_annealing.simulated_annealing import *
from algorithm.genetic_algorithm.genetics_algorithm import *
from algorithm.hill_climbing.steepest_ascent import *
from algorithm.hill_climbing.sideways_move import *
from algorithm.hill_climbing.random_restart import *
from algorithm.hill_climbing.stochastic import *
from bpp.initial_state import *

def plot_state(state, capacity, title, filename):
    """
    Memvisualisasikan state (konfigurasi bin packing) sebagai 
    stacked bar chart dan menyimpannya ke file.
    """
    non_empty_containers = [c for c in state if c]
    num_containers = len(non_empty_containers)

    if num_containers == 0:
        print("Tidak ada kontainer untuk divisualisasikan.")
        return

    fig, ax = plt.subplots(figsize=(max(6, num_containers * 1.5), 6))
    
    num_colors_needed = len(state) * 5
    cmap = plt.get_cmap('tab20')
    colors = [cmap(i) for i in np.linspace(0, 1, num_colors_needed)]
    
    container_labels = []
    
    for i, container in enumerate(non_empty_containers):
        container_label = f"Kontainer {i+1}"
        container_labels.append(container_label)
        
        current_bottom = 0
        total_size = 0
        
        for j, item in enumerate(container):
            item_size = item['ukuran']
            item_id = item['id']
            
            ax.bar(container_label, item_size, bottom=current_bottom,
                label=item_id, color=colors[(i * 5 + j) % num_colors_needed])
            
            ax.text(container_label, current_bottom + item_size / 2,
                    f"{item_id}\n({item_size})",
                    ha='center', va='center', color='black', fontsize=8)
            
            current_bottom += item_size
            total_size += item_size

    ax.axhline(y=capacity, color='red', linestyle='--', label=f"Kapasitas ({capacity})")
    ax.set_ylabel('Total Ukuran Terisi')
    ax.set_title(title)
    ax.legend(loc='upper right', bbox_to_anchor=(1.15, 1.0))
    ax.set_xticks(range(len(container_labels)))
    ax.set_xticklabels(container_labels)
    
    plt.tight_layout()
    plt.savefig(filename)
    print(f"Visualisasi state disimpan ke: {filename}")
    plt.close(fig)


def plot_experiment_history(history, title, filename):
    """
    Memvisualisasikan progres nilai objective function (skor) 
    selama iterasi dan menyimpannya ke file.
    """
    fig, ax = plt.subplots(figsize=(10, 6))
    
    ax.plot(history)
    
    ax.set_title(title)
    ax.set_xlabel('Iterasi (sampel per 100 iterasi)')
    ax.set_ylabel('Nilai Objective Function (Skor)')
    ax.grid(True)
    
    plt.tight_layout()
    plt.savefig(filename)
    print(f"Visualisasi eksperimen disimpan ke: {filename}")
    plt.close(fig)

def plot_sa_probability(history, title, filename):
    """
    Memvisualisasikan riwayat probabilitas penerimaan 
    solusi yang lebih buruk (e^-deltaE/T) selama iterasi.
    """
    # Karena kita tidak mencatat probabilitas di setiap iterasi,
    # scatter plot lebih cocok daripada line plot.
    fig, ax = plt.subplots(figsize=(10, 6))
    
    if not history:
        print(f"Tidak ada data probabilitas untuk di-plot di {filename}")
        ax.set_title(title + "\n(Tidak ada data)")
    else:
        x_values, y_values = zip(*history)
        ax.scatter(x_values, y_values, alpha=0.5, s=10)
    
    ax.scatter(x_values, y_values, alpha=0.5, s=10) # 's' adalah ukuran titik
    
    ax.set_title(title)
    ax.set_xlabel('Iterasi yang Telah Dilewati')
    ax.set_ylabel('Probabilitas Penerimaan (e^-ΔE/T)')
    ax.set_ylim(0, 1.1) # Probabilitas selalu antara 0 dan 1
    ax.grid(True)
    
    plt.tight_layout()
    plt.savefig(filename)
    print(f"Visualisasi probabilitas SA disimpan ke: {filename}")
    plt.close(fig)

def print_solution(state, capacity):
    """Mencetak solusi dalam format yang mudah dibaca."""
    # Filter kontainer kosong sebelum diurutkan
    non_empty_containers = [c for c in state if c]
    
    non_empty_containers.sort(key=lambda c: sum(item['ukuran'] for item in c), reverse=True)
    
    print("-" * 40)
    print(f"✅ Solusi Akhir Terbaik:")
    print(f"Total Kontainer Digunakan: {len(non_empty_containers)}")
    print("-" * 40)
    for i, container in enumerate(non_empty_containers):
        total_size = sum(item['ukuran'] for item in container)
        print(f"Kontainer {i + 1} (Total: {total_size}/{capacity}):")
        for item in container:
            print(f"  - {item['id']} ({item['ukuran']})")
    print("-" * 40)

def load_data_from_json(filepath):
    """Membaca data kapasitas dan barang dari file JSON."""
    try:
        with open(filepath, 'r') as f:
            data = json.load(f)
            
        # Validasi struktur JSON
        if "kapasitas_kontainer" not in data or "barang" not in data:
            print(f"Error: File JSON '{filepath}' harus memiliki key "
                  "'kapasitas_kontainer' dan 'barang'.", file=sys.stderr)
            sys.exit(1)
            
        kapasitas = data["kapasitas_kontainer"]
        daftar_barang = data["barang"]
        
        return kapasitas, daftar_barang
        
    except FileNotFoundError:
        print(f"Error: File tidak ditemukan di '{filepath}'", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError:
        print(f"Error: Gagal mem-parsing JSON dari '{filepath}'. "
              "Pastikan formatnya valid.", file=sys.stderr)
        sys.exit(1)

def save_to_json(state):
    """
    Mengubah state format internal (list[list[dict]])
    menjadi format ID (list[list[str]]) untuk output JSON.
    """
    id_list_state = []
    for container in state:
        # Hanya ambil 'id' dari setiap item di dalam kontainer
        id_list_container = [item['id'] for item in container]
        id_list_state.append(id_list_container)
    return id_list_state

# --- EKSEKUSI PROGRAM UTAMA ---
if __name__ == "__main__":
    # 1. Siapkan parser untuk argumen command-line
    parser = argparse.ArgumentParser(
        description="Selesaikan Bin Packing Problem menggunakan Simulated Annealing."
    )
    # Tambahkan argumen 'filepath' yang wajib diisi
    parser.add_argument(
        "filepath", 
        type=str, 
        help="Path menuju file input JSON."
    )

    parser.add_argument(
        "-a", "--algorithm",
        type=str,
        choices=['sa', 'ga', 'hc', 'sw', 'rr', 'st', 'all'],
        default='all',
        help="Pilih algoritma: 'sa', 'ga', 'hc', 'sw', 'rr', 'st', 'all'"
    )

    args = parser.parse_args()

    # 2. Muat data dari file JSON
    print(f"Membaca data dari: {args.filepath}")
    kapasitas, daftar_barang = load_data_from_json(args.filepath)

    all_run_results = {}

    algos_to_run = []
    if args.algorithm == 'sa':
        algos_to_run = ['sa']
    elif args.algorithm == 'ga':
        algos_to_run = ['ga']
    elif args.algorithm == 'hc':
        algos_to_run = ['hc']
    elif args.algorithm == 'sw':
        algos_to_run = ['sw']
    elif args.algorithm == 'rr':
        algos_to_run = ['rr']
    elif args.algorithm == 'st':
        algos_to_run = ['st']
    elif args.algorithm == 'all':
        algos_to_run = ['hc', 'sw', 'rr', 'sa', 'st', 'ga']

    if 'hc' in algos_to_run:
        print("\n" + "=" * 50)
        print("MEMULAI: STEEPEST ASCENT HILL CLIMBING (HC)")
        print("=" * 50)
        
        print("Membuat state awal (acak murni)...")
        # Kita gunakan inisialisasi acak murni khusus untuk HC
        initial_state_hc = generate_initial_state_random(daftar_barang, kapasitas)
        
        plot_state(initial_state_hc, kapasitas, 
                   "Visualisasi State Awal (HC)", "plot_state_awal_hc.png")
        
        start_time = time.time()
        final_solution, final_score, history_obj, history_prob, stuck_count = steepest_ascent_hill_climbing(initial_state_hc, kapasitas)
        duration = time.time() - start_time
        
        print("\n" + "--- HASIL STEEPEST ASCENT HC ---")
        print(f"Nilai Objective Function Akhir: {final_score:.6f}")
        print(f"Durasi Proses Pencarian: {duration:.4f} detik")
        print(f"Banyak Iterasi hingga Berhenti: {len(history_obj)}")
        
        print_solution(final_solution, kapasitas)
        
        plot_state(final_solution, kapasitas, 
                   "Visualisasi State Akhir (Hasil HC)", "plot_state_akhir_hc.png")
        plot_experiment_history(history_obj, 
                                "Riwayat Skor Steepest Ascent HC", "plot_eksperimen_hc.png")
        print("=" * 50)
        hc_results = {
            "algoritma": "Steepest Ascent Hill-Climbing",
            "nilai_obj_akhir": final_score,
            "durasi_detik": duration,
            "banyak_iterasi_berhenti": len(history_obj),
            # Gunakan fungsi konversi baru kita di sini
            "state_awal": save_to_json(initial_state_hc), 
            "state_akhir": save_to_json(final_solution)
        }
        all_run_results['hill_climbing'] = hc_results

    if 'sw' in algos_to_run:
        print("\n" + "=" * 50)
        print("MEMULAI: HILL CLIMBING WITH SIDEWAYS MOVE (HC)")
        print("=" * 50)
        
        print("Membuat state awal (acak murni)...")
        # Kita gunakan inisialisasi acak murni khusus untuk HC
        initial_state_hc = generate_initial_state_random(daftar_barang, kapasitas)
        
        plot_state(initial_state_hc, kapasitas, 
                   "Visualisasi State Awal (HC)", "plot_state_awal_sw.png")
       
        max_sideways_limit = 50
        start_time = time.time()
        final_solution, final_score, history_obj, history_prob, stuck_count = hc_with_sideways_move(initial_state_hc, kapasitas, max_sideways_limit)
        duration = time.time() - start_time
        
        print("\n" + "--- HASIL HILL CLIMBING WITH SIDEWAYS MOVE ---")
        print(f"Nilai Objective Function Akhir: {final_score:.6f}")
        print(f"Durasi Proses Pencarian: {duration:.4f} detik")
        print(f"Banyak Iterasi hingga Berhenti: {len(history_obj)}")
        
        print_solution(final_solution, kapasitas)
        
        plot_state(final_solution, kapasitas, 
                   "Visualisasi State Akhir (Hasil SW)", "plot_state_akhir_sw.png")
        plot_experiment_history(history_obj, 
                                "Riwayat Skor Hill-Climbing with Sideways Move", "plot_eksperimen_sw.png")
        print("=" * 50)
        sw_results = {
            "algoritma": "Hill-Climbing With Sideways Move",
            "nilai_obj_akhir": final_score,
            "durasi_detik": duration,
            "banyak_iterasi_berhenti": len(history_obj),
            # Gunakan fungsi konversi baru kita di sini
            "state_awal": save_to_json(initial_state_hc), 
            "state_akhir": save_to_json(final_solution)
        }
        all_run_results['hill_climbing_Sideways_Move'] = sw_results

    if 'rr' in algos_to_run:
        print("\n" + "=" * 50)
        print("MEMULAI: RANDOM RESTART HILL CLIMBING")
        print("=" * 50)
        
        print("Membuat state awal (acak murni)...")
        # Kita gunakan inisialisasi acak murni khusus untuk HC
        initial_state_hc = generate_initial_state_random(daftar_barang, kapasitas)
        
        plot_state(initial_state_hc, kapasitas, 
                   "Visualisasi State Awal (HC)", "plot_state_awal_rr.png")
        hasil_rr = {}
        max_restarts = 10
        hasil_rr = hc_random_restart(daftar_barang, kapasitas, max_restarts)

        final_solution = hasil_rr["state_akhir"]
        initial_solution_terbaik = hasil_rr["state_awal_terbaik"]
        final_score = hasil_rr["nilai_obj_akhir"]
        history_obj = hasil_rr["cost_history_terbaik"]
        
        print("\n" + "--- HASIL RANDOM RESTART HC ---")
        print(f"Nilai Objective Function Akhir: {final_score:.6f}")
        print(f"Durasi Proses Pencarian: {hasil_rr['durasi_detik']:.4f} detik")
        print(f"Banyak Iterasi per Restart: {hasil_rr['banyak_iterasi_per_restart']}")
        
        print_solution(final_solution, kapasitas)
        
        # Visualisasi state awal dan akhir dari RUN TERBAIK
        plot_state(initial_solution_terbaik, kapasitas, 
                   "Visualisasi State Awal (dari Run Terbaik)", "plot_state_awal_rr.png")
        plot_state(final_solution, kapasitas, 
                   "Visualisasi State Akhir (Hasil HC Restart)", "plot_state_akhir_rr.png")
        plot_experiment_history(history_obj, 
                                "Riwayat Skor (dari Run Terbaik)", "plot_eksperimen_rr.png")
        
        # Kumpulkan hasil
        all_run_results['Random_Restart'] = hasil_rr
    
    if 'st' in algos_to_run:
        print("\n" + "=" * 50)
        print("MEMULAI: STOCHASTIC HILL CLIMBING (HC)")
        print("=" * 50)
        
        print("Membuat state awal (acak murni)...")
        # Kita gunakan inisialisasi acak murni khusus untuk HC
        initial_state_hc = generate_initial_state_random(daftar_barang, kapasitas)
        
        plot_state(initial_state_hc, kapasitas, 
                   "Visualisasi State Awal (HC)", "plot_state_awal_st.png")
        
        start_time = time.time()
        final_solution, final_score, history_obj, history_prob, stuck_count = hc_stochastic(initial_state_hc, kapasitas)
        duration = time.time() - start_time
        
        print("\n" + "--- HASIL STOCHASTIC HC ---")
        print(f"Nilai Objective Function Akhir: {final_score:.6f}")
        print(f"Durasi Proses Pencarian: {duration:.4f} detik")
        print(f"Banyak Iterasi hingga Berhenti: {len(history_obj)}")
        
        print_solution(final_solution, kapasitas)
        
        plot_state(final_solution, kapasitas, 
                   "Visualisasi State Akhir (Hasil HC)", "plot_state_akhir_st.png")
        plot_experiment_history(history_obj, 
                                "Riwayat Skor Steepest Ascent HC", "plot_eksperimen_st.png")
        print("=" * 50)
        st_results = {
            "algoritma": "Stochastic Hill-Climbing",
            "nilai_obj_akhir": final_score,
            "durasi_detik": duration,
            "banyak_iterasi_berhenti": len(history_obj),
            # Gunakan fungsi konversi baru kita di sini
            "state_awal": save_to_json(initial_state_hc), 
            "state_akhir": save_to_json(final_solution)
        }
        all_run_results['hill_climbing'] = st_results
    
    if 'sa' in algos_to_run:
        print("\n" + "=" * 50)
        print("MEMULAI: SIMULATED ANNEALING (SA)")
        print("=" * 50)
        
        # SA butuh state awal
        print("Membuat state awal secara acak...")
        initial_state_sa = generate_initial_state_random(daftar_barang, kapasitas)
        
        plot_state(initial_state_sa, kapasitas, 
                   "Visualisasi State Awal (SA)", "plot_state_awal_sa.png")
        
        start_time = time.time()
        final_solution, final_score, history_obj, history_prob, stuck_count = simulated_annealing(initial_state_sa, kapasitas)
        duration = time.time() - start_time
        
        print("\n" + "--- HASIL SIMULATED ANNEALING ---")
        print(f"Nilai Objective Function Akhir: {final_score:.6f}")
        print(f"Durasi Proses Pencarian: {duration:.4f} detik")
        print(f"Frekuensi Menerima Solusi Buruk (Stuck Escape): {stuck_count} kali")
        
        print_solution(final_solution, kapasitas)
        
        plot_state(final_solution, kapasitas, 
                   "Visualisasi State Akhir (Hasil SA)", "plot_state_akhir_sa.png")
        plot_experiment_history(history_obj, 
                                "Riwayat Skor Simulated Annealing", "plot_eksperimen_sa.png")
        plot_sa_probability(history_prob, 
                            "Riwayat Probabilitas Penerimaan Solusi Buruk (e^-ΔE/T)", 
                            "plot_probabilitas_sa.png")
        print("=" * 50)
        sa_results = {
            "algoritma": "Simulated Annealing",
            "nilai_obj_akhir": final_score,
            "durasi_detik": duration,
            "frekuensi_stuck_escape": stuck_count,
            "state_awal": save_to_json(initial_state_sa),
            "state_akhir": save_to_json(final_solution)
        }
        all_run_results['simulated_annealing'] = sa_results

    if 'ga' in algos_to_run:
        print("\n" + "=" * 50)
        print("MEMULAI: GENETIC ALGORITHM (GA)")
        print("=" * 50)
        
        start_time = time.time()
        initial_solution_ga, final_solution, final_score, history_obj, history_prob, stuck_count = genetic_algorithm(daftar_barang, kapasitas)
        duration = time.time() - start_time
        
        print("Memvisualisasikan state awal terbaik (Generasi 0)...")
        plot_state(initial_solution_ga, kapasitas, 
                   "Visualisasi State Awal (GA - Terbaik Gen 0)", "plot_state_awal_ga.png")

        print("\n" + "--- HASIL GENETIC ALGORITHM ---")
        print(f"Nilai Objective Function Akhir: {final_score:.6f}")
        print(f"Durasi Proses Pencarian: {duration:.4f} detik")
        
        print_solution(final_solution, kapasitas)
        
        # Spesifikasi state awal tidak relevan untuk GA, kita langsung plot akhir
        plot_state(final_solution, kapasitas, 
                   "Visualisasi State Akhir (Hasil GA)", "plot_state_akhir_ga.png")
        plot_experiment_history(history_obj, 
                                "Riwayat Skor Genetic Algorithm (per Generasi)", 
                                "plot_eksperimen_ga.png")
        print("=" * 50)
        ga_results = {
            "algoritma": "Genetic Algorithm",
            "nilai_obj_akhir": final_score,
            "durasi_detik": duration,
            "banyak_generasi": len(history_obj),
            "state_awal_terbaik_gen_0": save_to_json(initial_solution_ga),
            "state_akhir": save_to_json(final_solution)
        }
        all_run_results['genetic_algorithm'] = ga_results

    output_filename = "results.json"
    print(f"\nMenyimpan hasil eksekusi lengkap ke '{output_filename}'...")
    try:
        with open(output_filename, 'w') as f:
            json.dump(all_run_results, f, indent=4)
        print(f"Berhasil menyimpan {output_filename}.")
    except Exception as e:
        print(f"Gagal menyimpan {output_filename}: {e}")
    
    print("\nSemua proses selesai.")