from laba5_list import recipes as default_recipes, Pricing as default_pricing

BASE_POTION_PRICE = 100
PROFIT_MARGIN_MULTIPLIER = 2.0


def get_potion_price(potion_name: str, recipes: dict = None, pricing: dict = None) -> int:
    try:
        active_recipes = recipes if recipes is not None else default_recipes
        active_pricing = pricing if pricing is not None else default_pricing

        if potion_name in active_recipes:
            recipe = active_recipes[potion_name]
            raw_material_cost = sum(active_pricing.get(ing, 25) for ing in recipe)
            return int(raw_material_cost * PROFIT_MARGIN_MULTIPLIER) + 20
        return BASE_POTION_PRICE
    except Exception as e:
        print(f"Помилка розрахунку ціни для {potion_name}: {e}")
        return BASE_POTION_PRICE


def sell_potions(potion_bag: dict, potions: list = None, pricing: dict = None) -> int:
    try:
        if not potion_bag or all(count <= 0 for count in potion_bag.values()):
            print("У вас немає зілля для продажу!")
            return 0

        total_earned = 0
        sold_items = []

        for potion_name, count in list(potion_bag.items()):
            if count > 0:
                unit_price = get_potion_price(potion_name, default_recipes, pricing)
                batch_income = unit_price * count
                total_earned += batch_income
                sold_items.append((potion_name, count, unit_price, batch_income))

        potion_bag.clear()

        print("\n--- ЧЕК ПРОДАЖУ ---")
        for name, count, unit_p, total_p in sold_items:
            print(f"  • {name} x{count} @ {unit_p} 💰 = {total_p} 💰")
        print(f"Загальний дохід: {total_earned} ")
        print("-------------------")

        return total_earned
    except Exception as e:
        print(f"Помилка під час продажу зілля: {e}")
        return 0
