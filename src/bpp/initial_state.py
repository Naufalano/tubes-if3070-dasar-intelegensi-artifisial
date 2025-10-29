import random

def generate_initial_state_first_fit(items, capacity):
    """
    Membuat state awal menggunakan heuristik First Fit Decreasing.
    """
    sorted_items = sorted(items, key=lambda x: x['ukuran'], reverse=True)
    containers = []
    
    for item in sorted_items:
        placed = False
        for container in containers:
            if sum(i['ukuran'] for i in container) + item['ukuran'] <= capacity:
                container.append(item)
                placed = True
                break
        if not placed:
            containers.append([item])
            
    return containers

def generate_initial_state_random(items, capacity):
    """
    Membuat state awal secara acak.
    Setiap barang ditempatkan di kontainer acak yang sudah ada
    atau di kontainer baru.
    """
    containers = []
    if not items:
        return containers

    containers.append([])

    for item in items:
        if random.random() < 0.8 and len(containers) > 0:
            idx = random.randrange(len(containers))
            containers[idx].append(item)
        else:
            containers.append([item])
            
    non_empty_containers = [c for c in containers if c]
    return non_empty_containers

def generate_initial_state(items, capacity, randomness=0.33):
    """
    Membuat state awal yang acak tapi masih 'masuk akal'.
    - randomness: seberapa sering item ditempatkan tidak optimal (0 = greedy, 1 = acak penuh)
    """
    containers = []
    for item in items:
        possible_containers = [
            container for container in containers
            if sum(i['ukuran'] for i in container) + item['ukuran'] <= capacity
        ]

        if possible_containers and random.random() > randomness:
            container = random.choice(possible_containers)
            container.append(item)
        else:
            containers.append([item])
    
    return containers