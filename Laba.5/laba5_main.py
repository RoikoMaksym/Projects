import random
from laba5_list import ingredients, potions, recipes
from laba5_func import craft_potion
from laba5_inventory import add_ingredient, show_inventory, can_craft, calculate_used_slots, MAX_INGREDIENT_SLOTS, MAX_INGREDIENT_STACK
from laba5_shop import sell_potions


ingredients_bag = {}

potion_bag = {}

day_count = 0
gold = 50
DAILY_RENT = 15
crafted_potion_types = set()


def new_day() -> bool:
    global day_count, gold
    day_count += 1
    print(f"\n{'=' * 50}")
    print(f"РОЗПОЧАВСЯ ДЕНЬ {day_count}!")

    try:
        if day_count > 1:
            gold -= DAILY_RENT
            print(f"Сплачено щоденну оренду майстерні: {DAILY_RENT}  (Залишок: {gold} )")

        random_items = random.sample(ingredients, 5)
        print(f"Отримано 5 щоденних інгредієнтів: {', '.join(random_items)}")

        added_count = 0
        for item in random_items:
            if add_ingredient(ingredients_bag, item, 1):
                added_count += 1

        used_slots = calculate_used_slots(ingredients_bag, MAX_INGREDIENT_STACK)
        print(f"Додано до сумки: {added_count}/5 інгредієнтів. Зайнято слотів: {used_slots}/{MAX_INGREDIENT_SLOTS}")
        return True
    except Exception as e:
        print(f"Помилка при отриманні інгредієнтів: {e}")
        return False


def inventory_check() -> None:
    try:
        print("\n--- ІНВЕНТАР АЛХІМІКА ---")
        show_inventory(ingredients_bag, potion_bag, gold)
    except Exception as e:
        print(f"Помилка при перегляді інвентаря: {e}")


def craft_menu() -> bool:
    global crafted_potion_types

    try:
        print("\n--- КРАФТ ЗІЛЛЯ ---")
        print("Доступні рецепти у книзі:")

        available_recipes = []
        for i, (potion_name, recipe) in enumerate(recipes.items(), 1):
            can_make = can_craft(ingredients_bag, potion_name, recipes)
            status = "✓ [Готово до крафту]" if can_make else "✗ [Бракує компонентів]"
            print(f"{i:2d}. {status} | {potion_name}: {', '.join(recipe)}")
            available_recipes.append(potion_name)

        print(" 0. Повернутися")

        user_input = input("\nВиберіть номер зілля для крафту: ").strip()
        if not user_input.isdigit():
            print("Введіть коректне число!")
            return False

        choice = int(user_input)
        if choice == 0:
            return False

        if 1 <= choice <= len(available_recipes):
            potion_name = available_recipes[choice - 1]

            if craft_potion(ingredients_bag, potion_bag, potion_name, recipes):
                crafted_potion_types.add(potion_name)
                print(f"✨ Успішно створено: {potion_name}!")
                return True
            else:
                print("Не вдалося створити зілля.")
        else:
            print("Невірний вибір номера зілля!")
        return False

    except Exception as e:
        print(f"Помилка крафту: {e}")
        return False


def shop_menu() -> bool:
    global gold

    try:
        print("\n--- РИНОК ЗІЛЛЯ ---")
        if not potion_bag or all(count <= 0 for count in potion_bag.values()):
            print("У вас немає готових зілль для продажу! Спочатку створіть їх у меню крафту.")
            return False

        earned = sell_potions(potion_bag, potions)
        gold += earned
        print(f"Всього золота в скарбниці: {gold} 💰")
        return True

    except Exception as e:
        print(f"Помилка продажу: {e}")
        return False


def check_endings() -> bool:
    try:
        if len(crafted_potion_types) >= 10:
            print("\n" + "=" * 50)
            print(" КОЛЕКЦІОНЕР")
            print(f"Ви створили {len(crafted_potion_types)} різних видів зілля!")
            print("Тепер ваша майстерня виглядає... як музей")
            print("=" * 50)
            return True

        # Кінцівка 2: Безсмертя ("Зілля безсмертя")
        if "Зілля безсмертя" in crafted_potion_types:
            print("\n" + "=" * 50)
            print(" БЕЗСМЕРТЯ ")
            print("Ви створили легендарне 'Зілля безсмертя'!")
            print("Ви змогли відкрите велике, але якою ціною...")
            print("=" * 50)
            return True

        if gold >= 10000:
            print("\n" + "=" * 50)
            print(" ВІДПУСТКА ")
            print(f"Ви накопичили {gold} золота!")
            print("Ваша майстерня зазнала великої слави, тому ви також відправляєтесь на відпочинок!")
            print("=" * 50)
            return True

        if gold < -1000:
            print("\n" + "=" * 50)
            print(" БАНКРУТСТВО! ")
            print(f"Ваш борг сягнув {abs(gold)} золота. Майстерню конфісковано!")
            print("=" * 50)
            return True

        if day_count >= 30 and gold < 1000 and len(crafted_potion_types) < 5:
            print("\n" + "=" * 50)
            print(" КІНЕЦЬ! ")
            print("Минув місяць, а ваша майстерня не змогла здобути нічого важливо... Щасливо наступної гри!")
            print("=" * 50)
            return True

        return False
    except Exception as e:
        print(f"Помилка перевірки кінцівок: {e}")
        return False


def game_menu() -> bool:
    menu_text = """

 МЕНЮ АЛХІМІКА

1. Переглянути інвентар
2. Створити зілля
3. Продати зілля
4. Наступний день
5. Вийти з гри
"""
    while True:
        try:
            print(menu_text)
            print(f"День: {day_count} | Золото: {gold} | Створено унікальних зілль: {len(crafted_potion_types)}")

            raw_choice = input("\nВиберіть дію (1-5): ").strip()
            if not raw_choice.isdigit():
                print("Введіть число від 1 до 5!")
                continue

            choice = int(raw_choice)
            if choice == 1:
                inventory_check()
            elif choice == 2:
                craft_menu()
                if check_endings():
                    return False
            elif choice == 3:
                shop_menu()
                if check_endings():
                    return False
            elif choice == 4:
                return True
            elif choice == 5:
                print("До побачення!")
                return False
            else:
                print("Невірний вибір! Оберіть пункт від 1 до 5.")

        except Exception as e:
            print(f"Помилка меню: {e}")


def main():
    print("Ласкаво просимо у вашу майстерню!")
    try:
        while True:
            new_day()

            if check_endings():
                break

            continue_game = game_menu()
            if not continue_game:
                break

            if check_endings():
                break

    except KeyboardInterrupt:
        print("\n\nГру перервано користувачем.")
    except Exception as e:
        print(f"\nКритична помилка виконання: {e}")
    finally:
        print("\n" + "=" * 50)
        print("ПІДСУМКОВА СТАТИСТИКА ГРИ:")
        print(f"  • Прожито днів: {day_count}")
        print(f"  • Накопичено золота: {gold} ")
        print(f"  • Створено унікальних видів зілля: {len(crafted_potion_types)}")
        print("Дякуємо за гру!")


if __name__ == "__main__":
    main()
