import random

# Fungsi objektif yang ingin dimaksimalkan
def f(x):
    return -x**2 + 10*x

# Hill Climbing
def hill_climb(f, x_start, step_size=0.1, max_iterations=1000):
    current_x = x_start
    current_value = f(current_x)

    for i in range(max_iterations):
        # Buat dua tetangga (kanan dan kiri)
        neighbors = [current_x + step_size, current_x - step_size]

        # Evaluasi semua tetangga
        neighbor_values = [f(x) for x in neighbors]

        # Ambil tetangga terbaik
        best_value = max(neighbor_values)
        best_neighbor = neighbors[neighbor_values.index(best_value)]

        # Jika tidak ada perbaikan, berhenti
        if best_value <= current_value:
            print(f"Stuck at local maximum after {i} iterations.")
            break

        # Update posisi
        current_x = best_neighbor
        current_value = best_value

    return current_x, current_value


# Jalankan algoritma
start = random.uniform(0, 10)
result_x, result_val = hill_climb(f, start)

print(f"Start: {start:.2f}")
print(f"Best solution: x = {result_x:.2f}, f(x) = {result_val:.2f}")
