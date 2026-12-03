from models import Habitmanager, Habit, Limithabit

def main():
    manager = Habitmanager("habits.json")

    while True:
        print("\n=== MIN HABIT TRACKER ===")
        print("1. Visa vanor")
        print("2. Lägg till vana")
        print("3. Checka in")
        print("4. Avsluta")

        val = input("Välj (1-4): ")

        if val == "1":
            habits = manager.get_habits()
            if not habits:
                print("Inga vanor tillagda än.")
            else:
                for i, h in enumerate(habits, 1):
                    print(f"{i}. {h.get_name()} (Antal: {h.get_count()})")

        elif val == "2":
            namn = input("Namn på vanan: ")
            if namn.strip():
                manager.add_habit(Habit(namn))
                print("Vanan tillagd!")
            else:
                print("Ogiltigt namn.")

        elif val == "3":
            habits = manager.get_habits()
            if not habits:
                print("Inga vanor finns tillagda!")
                continue

            for i, h in enumerate(habits, 1):
                print(f"{i}. {h.get_name()}")
            
            try:
                idx = int(input("Vilken vana vill du checka in? (nummer): ")) - 1
                
                # Kontrollerar att numret finns i listan för att undvika fel
                if 0 <= idx < len(habits):
                    habits[idx].check_in()
                    manager.save_to_json()
                    print("Incheckad!")
                else:
                    print("Ogiltigt nummer! Välj ett nummer som finns i listan.")
            except ValueError:
                print("Du måste skriva en siffra.")

        elif val == "4":
            print("Hej då!")
            break

if __name__ == "__main__":
    main()