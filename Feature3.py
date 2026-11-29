
# ECOQUEST: Recycling Collection Tracker
# Feature 3 - Green Goals
# Yara

from Collection import CollectionRecord
from Feature2 import AnalyticsEngine, FIRST_WEEK, LAST_WEEK


class GoalManager:

    def __init__(self, records, targets):
        self.__records = records
        self.__targets = targets
        self.__engine = AnalyticsEngine(records)

    # get the groups without repeating their names
    def get_groups(self):

        groups = set(self.__targets.keys())

        for record in self.__records.values():
            groups.add(record.group_name)

        groups = list(groups)
        groups.sort()

        return groups

    def get_target(self, group):

        return self.__targets.get(group)

    # set a new target or update an existing one
    def set_target(self, group, target):

        if group not in self.get_groups():
            return False
        #AI usage - debugging
        if not target > 0:
            return False

        self.__targets[group] = target

        return True

    # check how far the group is from its target
    def get_status(self, collected, target):

        if collected == 0:
            return "No progress"

        elif collected < target:
            return "In progress"

        elif collected == target:
            return "Target achieved"

        else:
            return "Target exceeded"

    def calculate_progress(self, start_week, end_week):

        selected = self.__engine.select_period(start_week, end_week)

        if selected is None:
            return None

        group_totals, material_totals = self.__engine.calculate_totals(selected)

        progress = []

        for group in self.get_groups():

            target = self.get_target(group)

            if target is not None:

                collected = group_totals.get(group, 0)

                percentage = collected / target * 100
                # AI help with max function
                remaining = max(0, target - collected)

                status = self.get_status(collected, target)

                progress.append((group, target, collected, percentage, remaining, status))

        return progress

    # the bar stops at 100% even if the group exceeds its target
    def build_progress_bar(self, percentage):

        filled = int(min(percentage, 100) / 5)

        return "[" + "#" * filled + "-" * (20 - filled) + "]"

    # display the progress for all groups
    def display_progress(self, start_week, end_week):

        progress = self.calculate_progress(start_week, end_week)

        if progress is None:
            print("Invalid week range.")
            return

        print("\n" + "=" * 60)
        print("ECOQUEST 52 | GREEN GOALS")
        print(f"Weeks {start_week} to {end_week}")
        print("=" * 60)

        achieved = 0

        for group, target, collected, percentage, remaining, status in progress:

            print(f"\n{group}")

            print(f"Collected: {collected:.2f} / {target:.2f} kg")

            print(f"{self.build_progress_bar(percentage)} {percentage:.2f}%")

            print(f"Remaining: {remaining:.2f} kg")

            print(f"Status: {status}")

            if collected >= target:
                achieved += 1

        if len(progress) == 0:
            print("No targets have been set yet.")

        print("\nGOAL SUMMARY")

        print(f"Targets achieved: {achieved} / {len(progress)}")

        print(f"Targets not achieved: {len(progress) - achieved}")

        for group in self.get_groups():

            if self.get_target(group) is None:
                print(f"{group}: No target set")

        print("=" * 60)


def run_goals(records, targets):

    manager = GoalManager(records, targets)

    while True:

        print("\nGREEN GOALS MENU")
        print("1. Set or update a group target")
        print("2. View progress within a week range")
        print("3. Return to main menu")

        choice = input("Choose an option: ").strip()

        if choice == "1":

            groups = manager.get_groups()

            if len(groups) == 0:
                print("No groups available.")
                continue

            for i in range(len(groups)):
                print(f"{i + 1}. {groups[i]}")

            try:

                number = int(input("Choose a group: "))

                if not 1 <= number <= len(groups):
                    print("Invalid group number.")
                    continue

                group = groups[number - 1]

                target = float(input("Enter target weight (kg): "))

            except ValueError:
                print("Please enter a valid number.")
                continue

            if manager.set_target(group, target):
                print("Target saved successfully.")

            else:
                print("Target must be a positive, finite number.")

        elif choice == "2":

            try:

                start_week = int(input("Enter starting week (1-52): "))

                end_week = int(input("Enter ending week (1-52): "))

            except ValueError:
                print("Please enter whole numbers.")
                continue

            if FIRST_WEEK <= start_week <= end_week <= LAST_WEEK:

                manager.display_progress(start_week, end_week)

            else:
                print("Invalid week range.")

        elif choice == "3":
            break

        else:
            print("Invalid option. Please try again.")


def main():

    records = {
        "R001": CollectionRecord("R001", "Eco Titans", "Paper", 30, 1),
        "R002": CollectionRecord("R002", "Eco Titans", "Glass", 20, 2),
        "R003": CollectionRecord("R003", "Green Falcons", "Plastic", 50, 2),
        "R004": CollectionRecord("R004", "Nature Crew", "Paper", 25, 3) }

    targets = {
        "Eco Titans": 80,
        "Green Falcons": 50,
        "Nature Crew": 20}

    run_goals(records, targets)


if __name__ == "__main__":
    main()
