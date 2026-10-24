import math
from collections import Counter

MAX_INGREDIENT_SLOTS = 25
MAX_INGREDIENT_STACK = 25
MAX_POTION_SLOTS = 10
MAX_POTION_STACK = 10


def calculate_used_slots(bag: dict, max_stack: int) -> int:
    try:
        total_slots = 0
        for count in bag.values():
            if count > 0:
                total_slots += math.ceil(count / max_stack)
        return total_slots
    except Exception as e:
        print(f"Помилка розрахунку слотів: {e}")
        return 0


def can_add_item(bag: dict, item_name: str, count: int, max_slots: int, max_stack: int) -> bool:
    try:
        current_slots = calculate_used_slots(bag, max_stack)
        current_count = bag.get(item_name, 0)
        current_item_slots = math.ceil(current_count / max_stack) if current_count > 0 else 0
        new_item_slots = math.ceil((current_count + count) / max_stack)
        additional_slots = new_item_slots - current_item_slots
        return (current_slots + additional_slots) <= max_slots
    except Exception as e:
        print(f"Помилка перевірки місткості: {e}")
        return False


def add_ingredient(bag: dict, item_name: str, count: int = 1) -> bool:
    try:
        if count <= 0:
            return False
        if can_add_item(bag, item_name, count, MAX_INGREDIENT_SLOTS, MAX_INGREDIENT_STACK):
            bag[item_name] = bag.get(item_name, 0) + count
            return True
        else:
            print(f"Інвентар інгредієнтів переповнений! Не вдалося додати {item_name}.")
            return False
    except Exception as e:
        print(f"Помилка додавання інгредієнта: {e}")
        return False


def add_potion(bag: dict, potion_name: str, count: int = 1) -> bool:
    try:
        if count <= 0:
            return False
        if can_add_item(bag, potion_name, count, MAX_POTION_SLOTS, MAX_POTION_STACK):
            bag[potion_name] = bag.get(potion_name, 0) + count
            return True
        else:
            print(f"Інвентар зілля переповнений! Не вдалося додати {potion_name}.")
            return False
    except Exception as e:
        print(f"Помилка додавання зілля: {e}")
        return False


def can_craft(ingredients_bag: dict, potion_name: str, recipes: dict) -> bool:
    try:
        if potion_name not in recipes:
            return False
        recipe = recipes[potion_name]
        req_counts = Counter(recipe)
        for item, required_qty in req_counts.items():
            if ingredients_bag.get(item, 0) < required_qty:
                return False
        return True
    except Exception as e:
        print(f"Помилка перевірки рецепта: {e}")
        return False


def show_inventory(ingredients_bag: dict, potion_bag: dict, gold: int) -> None:
    try:
        ing_slots = calculate_used_slots(ingredients_bag, MAX_INGREDIENT_STACK)
        pot_slots = calculate_used_slots(potion_bag, MAX_POTION_STACK)

        print(f"Баланс золота: {gold} \n")
        print(f"Інгредієнти (Слоти: {ing_slots}/{MAX_INGREDIENT_SLOTS}, ліміт стаку: {MAX_INGREDIENT_STACK}):")
        if not ingredients_bag or all(v == 0 for v in ingredients_bag.values()):
            print("  (порожньо)")
        else:
            for item, count in sorted(ingredients_bag.items()):
                if count > 0:
                    slots_taken = math.ceil(count / MAX_INGREDIENT_STACK)
                    print(f"  - {item}: {count} шт. [слотів: {slots_taken}]")

        print(f"\n Зілля (Слоти: {pot_slots}/{MAX_POTION_SLOTS}, ліміт стаку: {MAX_POTION_STACK}):")
        if not potion_bag or all(v == 0 for v in potion_bag.values()):
            print("  (порожньо)")
        else:
            for potion, count in sorted(potion_bag.items()):
                if count > 0:
                    slots_taken = math.ceil(count / MAX_POTION_STACK)
                    print(f"  - {potion}: {count} шт. [слотів: {slots_taken}]")
    except Exception as e:
        print(f"Помилка відображення інвентаря: {e}")
