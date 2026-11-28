import random

LOCATIONS = [
    "Пещера ITSTEP, "
    "Логово потужного генератора, "
    "Устращающий 20 кабинет, "
]

CLASSES = {
    "Человек паук": {"hp": 120, "attack": 40, "item": "Паутина"},
    "Ярик": {"hp": 200, "attack": 35, "item": "Пипидастр"},
    "Рыба Антон": {"hp": 150, "attack": 30, "item": "Уха"}
}

def create_hero(name, hero_class):
    if hero_class not in CLASSES:
        hero_class = "Рыба Антон"
    base = CLASSES[hero_class]
    return {
        "name": name,
        "class": hero_class,
        "hp": base["hp"],
        "attack": base["attack"],
        "inventory": [base["item"], "Живчик"],
        "start_location": random.choice(LOCATIONS)
    }

def show_stats(hero):
    print(f"\n--- {hero['name']} ({hero['class']}) ---")
    print(f"HP: {hero['hp']} | Атака: {hero['attack']}")
    print("Инвентарь:", ",".join(hero["inventory"]))
    print("Стартова локация", hero["start_location"])