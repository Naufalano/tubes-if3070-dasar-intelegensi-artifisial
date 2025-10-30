import random

def generate_initial_state_random(items, capacity):
    """
    Membuat state awal secara acak. Setiap barang ditempatkan di kontainer acak yang sudah ada atau di kontainer baru.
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