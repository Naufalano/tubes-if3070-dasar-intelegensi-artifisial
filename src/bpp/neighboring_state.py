import copy
import random

def get_random_neighbor(state, capacity):
    """
    Menghasilkan SATU state tetangga secara acak.
    Memilih antara 2 move yang diizinkan oleh spesifikasi.
    """
    neighbor = copy.deepcopy(state)
    num_containers = len(neighbor)
    
    if num_containers == 0:
        return neighbor

    move_type = random.randint(0, 1)

    if move_type == 0 or num_containers < 2:
        source_container_idx = random.randrange(num_containers)
        while not neighbor[source_container_idx]: 
            neighbor.pop(source_container_idx)
            num_containers = len(neighbor)
            if num_containers == 0: return copy.deepcopy(state)
            source_container_idx = random.randrange(num_containers)
        
        item_idx = random.randrange(len(neighbor[source_container_idx]))
        item_to_move = neighbor[source_container_idx].pop(item_idx)

        if random.random() < 0.5 or num_containers == 0:
             neighbor.append([item_to_move])
        else:
            dest_container_idx = random.randrange(num_containers)
            neighbor[dest_container_idx].append(item_to_move)

        if not neighbor[source_container_idx]:
            neighbor.pop(source_container_idx)
    
    else:
        try:
            non_empty_indices = [i for i, c in enumerate(neighbor) if c]
            if len(non_empty_indices) < 2:
                return neighbor
                
            c1_idx, c2_idx = random.sample(non_empty_indices, 2)
        except ValueError:
             return neighbor

        item1_idx = random.randrange(len(neighbor[c1_idx]))
        item2_idx = random.randrange(len(neighbor[c2_idx]))
        
        item1 = neighbor[c1_idx][item1_idx]
        item2 = neighbor[c2_idx][item2_idx]
        neighbor[c1_idx][item1_idx] = item2
        neighbor[c2_idx][item2_idx] = item1

    return neighbor

def get_all_neighbors(state):
    """
    Menghasilkan SEMUA state tetangga (neighbors) berdasarkan 2 move:
    1. Pindahkan satu barang ke kontainer lain (termasuk baru)
    2. Tukar dua barang dari dua kontainer berbeda
    
    Bekerja dengan state: list[list[dict]]
    """
    neighbors = []
    num_containers = len(state)
    
    for c1_idx in range(num_containers):
        for item1_idx in range(len(state[c1_idx])):
            
            # Ambil item yang akan dipindah/ditukar
            item_to_move = state[c1_idx][item1_idx]
            
            # --- Move 1: Pindahkan barang ---
            
            # 1a. Pindahkan ke kontainer LAIN yang sudah ada
            for c2_idx in range(num_containers):
                if c1_idx == c2_idx:
                    continue
                    
                new_state = copy.deepcopy(state)
                # Ambil item dari c1
                moved_item = new_state[c1_idx].pop(item1_idx)
                # Masukkan ke c2
                new_state[c2_idx].append(moved_item)
                # Tambahkan state baru (bersihkan kontainer kosong)
                neighbors.append([c for c in new_state if c])

            # 1b. Pindahkan ke kontainer BARU
            new_state_baru = copy.deepcopy(state)
            moved_item_baru = new_state_baru[c1_idx].pop(item1_idx)
            # Buat kontainer baru untuk item ini
            new_state_baru.append([moved_item_baru])
            neighbors.append([c for c in new_state_baru if c])

            # --- Move 2: Tukar barang ---
            # Loop c2_idx dari c1_idx + 1 untuk menghindari duplikat tukar
            for c2_idx in range(c1_idx + 1, num_containers):
                for item2_idx in range(len(state[c2_idx])):
                    
                    item_to_swap = state[c2_idx][item2_idx]
                    
                    new_state_swap = copy.deepcopy(state)
                    
                    # Lakukan penukaran
                    new_state_swap[c1_idx][item1_idx] = item_to_swap
                    new_state_swap[c2_idx][item2_idx] = item_to_move
                    
                    neighbors.append(new_state_swap)
            
    return neighbors