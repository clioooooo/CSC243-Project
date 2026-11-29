
# Yara
from RecyclingTracker import RecyclingTracker
from Feature2 import run_analytics
from Feature3 import run_goals
from visualization import run_visualization
from competition import run_competition
from material_lab import run_material_lab
from simulator import run_simulator
from Insights import run_insights
from OrganicDigestion import offer_organic_analysis
FILENAME = "collections.json"
MATERIALS = ["Paper", "Plastic", "Glass", "Metal", "Organic"]
def main():
    tracker = RecyclingTracker()
    tracker.add_record("R001", "Eco Titans", "Paper", 30, 1)
    tracker.add_record("R002", "Eco Titans", "Organic", 20, 2)
    tracker.add_record("R003", "Green Falcons", "Plastic", 50, 2)
    tracker.add_record("R004", "Nature Crew", "Glass", 25, 3)
    targets = {
        "Eco Titans": 80,
        "Green Falcons": 50,
        "Nature Crew": 20}

    while True:
        print("\n" + "=" * 60)
        print("ECOQUEST 52 | RECYCLING COLLECTION TRACKER")
        print("=" * 60)

        print("1. Add collection")
        print("2. Edit collection")
        print("3. Delete collection")
        print("4. Search collection")
        print("5. Recycling analytics")
        print("6. Targets and progress")
        print("7. Compare two weeks")
        print("8. Visualization Studio")
        print("9. EcoLeague")
        print("10. Material Fingerprint")
        print("11. What-If Simulator")
        print("12. EcoStory Insights")
        print("13. Save")
        print("14. Load")
        print("15. Exit")

        choice = input("Choose an option: ").strip()

        # 1 and 2 add or edit a collection
        if choice in ("1", "2"):

            ID = input("Collection ID: ").strip().upper()
            group = input("Group name: ").strip().title()

            for i in range(len(MATERIALS)):
                print(f"{i + 1}. {MATERIALS[i]}")

            print(f"{len(MATERIALS) + 1}. Other")

            try:

                number = int(input("Choose material: "))

                if 1 <= number <= len(MATERIALS):

                    material = MATERIALS[number - 1]

                elif number == len(MATERIALS) + 1:

                    material = input("Material name: ").strip().title()

                else:

                    print("Invalid material choice.")
                    continue

                weight = float(input("Weight (kg): "))
                week = int(input("Week (1-52): "))

            except ValueError:

                print("Invalid numerical input.")
                continue

            if choice == "1":

                success = tracker.add_record(
                    ID, group, material, weight, week)

            else:

                success = tracker.edit_record(
                    ID, group, material, weight, week)

            if success:

                print("Collection saved successfully.")

                offer_organic_analysis(tracker.records[ID])

            else:

                print("Collection rejected. Check ID, group, material, weight and week.")

        # 3 delete a collection
        elif choice == "3":

            ID = input("Collection ID: ").strip().upper()

            if tracker.delete_record(ID):

                print("Collection deleted.")

            else:

                print("Collection not found.")

        # 4 search for a collection
        elif choice == "4":

            ID = input("Collection ID: ").strip().upper()

            record = tracker.search_record(ID)

            if record:

                print(f"ID: {record.ID}")
                print(f"Group: {record.group_name}")
                print(f"Material: {record.material_type}")
                print(f"Weight: {record.weight:.2f} kg")
                print(f"Week: {record.week}")

            else:

                print("Collection not found.")

        # 5 recycling analytics
        elif choice == "5":

            run_analytics(tracker.records)

        # 6 green goals
        elif choice == "6":

            run_goals(tracker.records, targets)

        # 7 weekly comparison
        elif choice == "7":

            try:

                week1 = int(input("First week: "))
                week2 = int(input("Second week: "))

            except ValueError:

                print("Enter whole numbers.")
                continue

            if not 1 <= week1 <= 52 or not 1 <= week2 <= 52:

                print("Invalid weeks.")
                continue

            first, second, difference, overall = tracker.compare_records(
                week1, week2)

            for group in difference:

                print(f"{group}: {first[group]:.2f} kg -> "
                      f"{second[group]:.2f} kg | "
                      f"Change: {difference[group]:+.2f} kg")

            print(f"Overall difference: {overall:+.2f} kg")

        # 8  visualization studio
        elif choice == "8":

            run_visualization(tracker.records)

        # 9 ecoleague
        elif choice == "9":

            run_competition(tracker.records, targets)

        # 10 material fingerprint
        elif choice == "10":

            run_material_lab(tracker.records)

        # 11 what-if simulator
        elif choice == "11":

            run_simulator(tracker.records, targets)

        # 12 ecostory
        elif choice == "12":

            run_insights(tracker.records, targets)

        # 13 save
        elif choice == "13":

            try:

                tracker.save(FILENAME, targets)

                print("Data saved.")

            except OSError:

                print("Could not save data.")

        # 14 load
        elif choice == "14":

            try:

                targets = tracker.load(FILENAME)

                print("Data loaded.")

            except FileNotFoundError:

                print("No saved file found.")

            except (OSError, ValueError, KeyError, TypeError):

                print("Could not load data.")

        # 15 exit
        elif choice == "15":

            print("Goodbye!")
            break

        else:

            print("Invalid menu choice.")


if __name__ == "__main__":
    main()
