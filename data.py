import json
from champions import ALL_CHAMPIONS

import os
import sys

if getattr(sys, "frozen", False):
    BASE_DIR = os.path.dirname(sys.executable)
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

POOL_FILE = os.path.join(BASE_DIR, "pool.json")

def load_pool():
    with open(POOL_FILE, "r") as file:
        pool = json.load(file)

    # Validate pool
    champion_set = set(ALL_CHAMPIONS)

    for role, champions in pool.items():
        for champion in champions:
            if champion not in champion_set:
                print(f"⚠ Warning: '{champion}' in '{role}' is not in champions.py")

    return pool


def save_pool(pool):
    with open(POOL_FILE, "w") as file:
        json.dump(pool, file, indent=4)


def is_selected(pool, role, champion):
    return champion in pool.get(role, [])


def toggle_champion(pool, role, champion):

    pool.setdefault(role, [])

    if champion in pool[role]:
        pool[role].remove(champion)
    else:
        pool[role].append(champion)

    pool[role].sort()

    save_pool(pool)