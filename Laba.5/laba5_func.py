from collections import Counter
from laba5_inventory import can_craft, can_add_item, add_potion, MAX_POTION_SLOTS, MAX_POTION_STACK
from laba5_list import recipes as default_recipes


def craft_potion(ingredients_bag: dict, potion_bag: dict, potion_name: str, recipes: dict = None) -> bool:

    try:
        active_recipes = recipes if recipes is not None else default_recipes

        if potion_name not in active_recipes:
            print("Такого рецепта не існує!")
            return False

        if not can_craft(ingredients_bag, potion_name, active_recipes):
            print("Не вистачає інгредієнтів в інвентарі!")
            return False

        # Verify output capacity before consuming ingredients (atomic safety)
        if not can_add_item(potion_bag, potion_name, 1, MAX_POTION_SLOTS, MAX_POTION_STACK):
            print("Інвентар зілля переповнений! Неможливо зберегти готове зілля.")
            return False

        recipe_items = active_recipes[potion_name]
        req_counts = Counter(recipe_items)

        for item, count in req_counts.items():
            ingredients_bag[item] -= count
            if ingredients_bag[item] <= 0:
                del ingredients_bag[item]

        add_potion(potion_bag, potion_name, 1)
        return True

    except Exception as e:
        print(f"Помилка процесу крафту: {e}")
        return False


def craft(potion_name: str) -> bool:
    mock_ing = {}
    mock_pot = {}
    return craft_potion(mock_ing, mock_pot, potion_name, default_recipes)

if __name__ == "__main__":
    bla = input("Введіть назву зілля для крафту: ")
    craft(bla)
