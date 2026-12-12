import random

def get_random_from_file(filename):

    with open(filename, "r", encoding="utf-8") as file:
        lines = file.readlines()

    items = []

    for line in lines:
        new_items = line.strip()
        items.append(new_items)

    random_item = random.choice(items)

    return random_item