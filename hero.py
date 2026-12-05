# import random
#
# LOCATIONS = [
#     "Пещера ITSTEP, "
#     "Логово потужного генератора, "
#     "Устращающий 20 кабинет, "
# ]
#
# CLASSES = {
#     "Человек паук": {"hp": 120, "attack": 40, "item": "Паутина"},
#     "Ярик": {"hp": 200, "attack": 35, "item": "Пипидастр"},
#     "Рыба Антон": {"hp": 150, "attack": 30, "item": "Уха"}
# }
#
# def create_hero(name, hero_class):
#     if hero_class not in CLASSES:
#         hero_class = "Рыба Антон"
#     base = CLASSES[hero_class]
#     return {
#         "name": name,
#         "class": hero_class,
#         "hp": base["hp"],
#         "attack": base["attack"],
#         "inventory": [base["item"], "Живчик"],
#         "start_location": random.choice(LOCATIONS)
#     }
#
# def show_stats(hero):
#     print(f"\n--- {hero['name']} ({hero['class']}) ---")
#     print(f"HP: {hero['hp']} | Атака: {hero['attack']}")
#     print("Инвентарь:", ",".join(hero["inventory"]))
#     print("Стартова локация", hero["start_location"])






class Hero:
    fraction = "Левый порваный носок Зеленского с 2017 года"

    def __init__(self, name, hp=50, attack=75, defense=75, level=1):
        self.name = name
        self.hp = 0
        self.hp = hp
        self.attack = attack
        self.defense = defense
        self.level = level

    def __str__(self):
        return(f"Hero: {self.name} | Level: {self.level} | HP: {self.hp} | Attack {self.attack} | Defense {self.defense}")

# тест - потом удаляем к чертям
char_1 = Hero("Дрон P1Sun",50, 75, 75, 1)
print(char_1)