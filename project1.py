import os
import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FOODS_FILE = os.path.join(BASE_DIR, "foods.txt")
CONSUMED_FILE = os.path.join(BASE_DIR, "consumed.txt")
GOAL_FILE = os.path.join(BASE_DIR, "goal.txt")


# ---------------- Load Foods ----------------
def load_foods():
    foods = {}
    try:
        with open(FOODS_FILE, "r") as f:
            for line in f:
                parts = line.strip().split(",")
                if len(parts) != 3:
                    continue  # skip bad lines
                name, cal, cat = parts
                foods[name.lower()] = {"cal": float(cal), "cat": cat}
    except FileNotFoundError:
        pass
    return foods


# ---------------- Save Food ----------------
def save_food(name, calories, category):
    with open(FOODS_FILE, "a") as f:
        f.write(f"{name},{calories},{category}\n")
print("Saving to:", FOODS_FILE)


# ---------------- Add Food ----------------
def add_food(foods):
    name = input("Food name: ").lower()
    if name in foods:
        print("Food already exists!")
        return

    calories = float(input("Calories per 100g: "))
    category = input("Category: ")

    foods[name] = {"cal": calories, "cat": category}
    save_food(name, calories, category)

    print(f"✔ {name} added!")


# ---------------- Log Consumed Food (Multiple Items) ----------------
def log_consumed(foods):
    print("\nSelect meal time:")
    print("1. Breakfast")
    print("2. Lunch")
    print("3. Dinner")
    print("4. Snack")
    meal_choice = input("Choose (1-4): ")

    meal_map = {
        "1": "Breakfast",
        "2": "Lunch",
        "3": "Dinner",
        "4": "Snack"
    }

    meal_time = meal_map.get(meal_choice, "Unknown")

    # Ask how many items to log at once
    count = int(input("\nHow many food items do you want to log? "))

    date = datetime.date.today().strftime("%Y-%m-%d")

    for i in range(count):
        print(f"\n--- Item {i+1} ---")
        food_name = input("Food name: ").lower()

        if food_name not in foods:
            print("Food not found! Please add it first.")
            continue

        qty = float(input("Quantity in grams: "))
        cal_per_100 = foods[food_name]["cal"]
        total_cal = (qty / 100) * cal_per_100

        with open(CONSUMED_FILE, "a") as f:
            f.write(f"{date}|{meal_time}|{food_name}|{qty}|{total_cal}\n")

        print(f"✔ Logged {qty}g of {food_name} → {total_cal:.1f} cal")

    print(f"\n✔ All {count} items logged under {meal_time}!\n")


# ---------------- Load Consumed Log ----------------
def load_log():
    log = []
    try:
        with open(CONSUMED_FILE, "r") as f:
            for line in f:
                date, meal, food, qty, cal = line.strip().split("|")
                log.append({
                    "date": date,
                    "meal": meal,
                    "food": food,
                    "qty": float(qty),
                    "cal": float(cal)
                })
    except FileNotFoundError:
        pass
    return log


# ---------------- Set Calorie Goal ----------------
def set_goal():
    goal = input("Enter your daily calorie goal: ")
    with open(GOAL_FILE, "w") as f:
        f.write(goal)
    print(f"✔ Daily goal set to {goal} calories")


def load_goal():
    try:
        with open(GOAL_FILE, "r") as f:
            return float(f.read().strip())
    except:
        return None


# ---------------- View Summary ----------------
def view_summary():
    logs = load_log()
    if not logs:
        print("\nNo food logged yet!")
        return

    today = datetime.date.today().strftime("%Y-%m-%d")
    today_log = [x for x in logs if x["date"] == today]

    if not today_log:
        print("\nNo entries for today!")
        return

    goal = load_goal()

    print("\n------ DAILY SUMMARY ------")
    print(f"Date: {today}")

    total_cal = 0
    meal_groups = {
        "Breakfast": [],
        "Lunch": [],
        "Dinner": [],
        "Snack": []
    }

    for item in today_log:
        meal_groups[item["meal"]].append(item)
        total_cal += item["cal"]

    # Print meal-wise summary
    for meal in meal_groups:
        print(f"\n--- {meal} ---")
        if meal_groups[meal]:
            for item in meal_groups[meal]:
                print(f"{item['food']} - {item['qty']}g - {item['cal']} cal")
        else:
            print("No items logged.")

    print("\n----------------------------")
    print(f"Total Calories Today: {total_cal:.1f} cal")

    if goal:
        print(f"Daily Goal: {goal} cal")
        if total_cal > goal:
            print("⚠ You exceeded your goal!")
        else:
            print("✔ Within goal!")

    print("----------------------------\n")


# ---------------- Clear Log ----------------
def clear_log():
    with open(CONSUMED_FILE, "w") as f:
        pass
    print("✔ Daily log cleared.")


# ---------------- Main ----------------
def main():
    foods = load_foods()

    while True:
        print("\n===== CALORIE TRACKER =====")
        print("1. Add Food")
        print("2. Log Consumed Food")
        print("3. View Daily Summary")
        print("4. Set Calorie Goal")
        print("5. Clear Log")
        print("6. Exit")

        choice = input("Choose: ")

        if choice == "1":
            add_food(foods)
        elif choice == "2":
            log_consumed(foods)
        elif choice == "3":
            view_summary()
        elif choice == "4":
            set_goal()
        elif choice == "5":
            clear_log()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
