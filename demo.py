"""Role 5 demo: compare Propositional Logic and CSP on the same meal data."""
from data import load_meals
from logic_solver import recommend as logic_recommend
from csp_solver import recommend as csp_recommend

DATA_FILE = "meals_100.csv"

SCENARIOS = {
    "1": ("T1 - Proposal example", {
        "max_budget": 30,
        "cuisine": "Italian",
        "meal_time": "Dinner",
        "allergies": ["Nuts"],
    }),
    "2": ("T5 - Strict case", {
        "max_budget": 15,
        "cuisine": "Diner",
        "meal_time": "Breakfast",
        "allergies": ["Nuts", "Dairy"],
    }),
    "3": ("T6 - No-match case", {"max_budget": 0}),
}


def show_meals(meals, matching_ids):
    matching_ids = set(matching_ids)
    matches = [meal for meal in meals if meal["id"] in matching_ids]
    if not matches:
        print("No matching meals found.")
        return
    for meal in matches:
        print(f"ID: {meal['id']} | {meal['name']} | {meal['cuisine']} | {meal['price']} SAR")


def run_demo(meals, requirements, scenario_name="Custom requirements"):
    print(f"\n--- {scenario_name} ---")
    print("Requirements:", requirements)

    logic_ids, logic_metrics = logic_recommend(meals, requirements)
    csp_ids, csp_metrics = csp_recommend(meals, requirements)

    print("\n=== PROPOSITIONAL LOGIC ===")
    show_meals(meals, logic_ids)
    print(f"Matches: {len(logic_ids)}")
    print(f"Time: {logic_metrics['time_ms']:.4f} ms")
    print(f"Evaluations: {logic_metrics['evaluations']}")

    print("\n=== CSP ===")
    show_meals(meals, csp_ids)
    print(f"Matches: {len(csp_ids)}")
    print(f"Time: {csp_metrics['time_ms']:.4f} ms")
    print(f"Evaluations: {csp_metrics['evaluations']}")
    print(f"Assignments tried: {csp_metrics['assignments_tried']}")

    same = set(logic_ids) == set(csp_ids)
    print("\n=== COMPARISON ===")
    print("Both solvers returned the same meals:", "YES" if same else "NO")
    if not same:
        print("Only Logic:", sorted(set(logic_ids) - set(csp_ids)))
        print("Only CSP:", sorted(set(csp_ids) - set(logic_ids)))


def custom_requirements():
    requirements = {}
    budget = input("Maximum budget in SAR (Enter to skip): ").strip()
    if budget:
        try:
            requirements["max_budget"] = int(budget)
        except ValueError:
            print("Budget must be a whole number.")
            return None

    cuisine = input("Cuisine (Enter to skip): ").strip()
    if cuisine:
        requirements["cuisine"] = cuisine

    meal_time = input("Meal time: Breakfast, Lunch, or Dinner (Enter to skip): ").strip()
    if meal_time:
        requirements["meal_time"] = meal_time

    allergies = input("Allergies separated by commas (Enter to skip): ").strip()
    if allergies:
        requirements["allergies"] = [item.strip() for item in allergies.split(",") if item.strip()]
    return requirements


def main():
    try:
        meals = load_meals(DATA_FILE)
    except FileNotFoundError:
        print(f"Cannot find {DATA_FILE}. Keep demo.py and the CSV file in the same folder.")
        return

    print("========================================")
    print("       MEAL RECOMMENDATION SYSTEM")
    print("       Logic vs. CSP comparison")
    print("========================================")
    print("1. T1 - Proposal example")
    print("2. T5 - Strict case")
    print("3. T6 - No-match case")
    print("4. Enter custom requirements")
    choice = input("Choose an option (1-4): ").strip()

    if choice in SCENARIOS:
        name, requirements = SCENARIOS[choice]
        run_demo(meals, requirements, name)
    elif choice == "4":
        requirements = custom_requirements()
        if requirements is not None:
            run_demo(meals, requirements)
    else:
        print("Invalid choice. Please run the demo again.")


if __name__ == "__main__":
    main()
