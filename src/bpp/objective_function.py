W_OVER_CAPACITY = 1000.0   
W_DENSITY_REWARD = 0.01  

def objective_function(state, kapasitas):
    """
    Menghitung skor (cost) dari sebuah state.
    Semakin kecil nilai fungsi, semakin optimal solusi yang dihasilkan.
    f(S) = (n) + (W_penalti * TotalKelebihan) - (W_kepadatan * TotalRewardKepadatan)
    """
    penalty_over_capacity = 0
    density_reward = 0
    used_containers = 0
    
    for container in state:
        if not container:
            continue
        
        used_containers += 1
        current_size = sum(item['ukuran'] for item in container)
        
        if current_size > kapasitas:
            penalty_over_capacity += (current_size - kapasitas)
        
        fullness_ratio = current_size / kapasitas
        density_reward += fullness_ratio ** 2

    total_score = (used_containers) + (penalty_over_capacity * W_OVER_CAPACITY) - (density_reward * W_DENSITY_REWARD)
                  
    return total_score