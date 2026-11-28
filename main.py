from hero import CLASSES, create_hero, show_stats



def main():
    print("=== PYTHONPROLAB STUDIO: DUNGEON CODE ===")
    name = input("Введите имя героя: ").strip() or "НоуНейм"
    print("Доступные классы:", ", ".join(CLASSES))
    hero_class = input("Выбери класс: ").strip().capitalize()

    if hero_class not in CLASSES:
        print("Такого класса нету, автоматично берем клас Рыба Антон.")

    player = create_hero(name, hero_class)
    show_stats(player)


if __name__ == "__main__":
    main()