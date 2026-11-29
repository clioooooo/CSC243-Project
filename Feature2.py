# ECOQUEST: Recycling Collection Tracker
# Feature 2 - Recycling Analytics Engine
# Yara

from Collection import CollectionRecord

FIRST_WEEK = 1
LAST_WEEK = 52


class AnalyticsEngine:

    def __init__(self, records):
        self.__records = records

    # to select within the week range.
    def select_period(self, start_week, end_week):

        if not FIRST_WEEK <= start_week <= end_week <= LAST_WEEK:
            return None

        return [record for record in self.__records.values()
                if start_week <= record.week <= end_week]

    # Calculate total weight
    def calculate_totals(self, selected_records):

        group_totals = {}
        material_totals = {}

        for record in selected_records:

            group = record.group_name
            material = record.material_type
            weight = record.weight

            group_totals[group] = group_totals.get(group, 0) + weight

            material_totals[material] = material_totals.get(material, 0) + weight

        return group_totals, material_totals

    # Rank groups from highest to lowest weight.
    def rank_groups(self, group_totals):

        groups = list(group_totals.keys())
        groups.sort()

        weights = list(set(group_totals.values()))
        weights.sort()
        weights.reverse()

        ranking = []

        for weight in weights:
            for group in groups:
                if group_totals[group] == weight:
                    ranking.append((group, weight))

        return ranking

    # for groups that tied the rank
        def find_champions(self, ranking):
        # for groups that tied the rank
        if len(ranking) == 0:
            return []

        highest_weight = ranking[0][1]

        return [group for group, weight in ranking
                if weight == highest_weight]

    def calculate_statistics(self, selected_records):

        weights = [record.weight for record in selected_records]

        count = len(weights)

        if count == 0:
            return 0, 0, 0, 0, 0

        total = sum(weights)
        average = total / count

        return count, total, average, min(weights), max(weights)


# print the analytical report.
def display_report(engine, start_week, end_week):

    selected = engine.select_period(start_week, end_week)

    if selected is None:
        print("Invalid week range.")
        return

    print("\n" + "=" * 50)
    print("ECOQUEST 52 | RECYCLING ANALYTICS")
    print(f"Weeks {start_week} to {end_week}")
    print("=" * 50)

    if len(selected) == 0:
        print("No collections in this period.")
        return

    group_totals, material_totals = engine.calculate_totals(selected)

    ranking = engine.rank_groups(group_totals)

    champions = engine.find_champions(ranking)

    count, total, average, minimum, maximum = engine.calculate_statistics(selected)

    print("\nGROUP LEADERBOARD")
    print(f"{'Group':<25}{'Weight (kg)':>15}")
    print("-" * 40)

    for group, weight in ranking:
        print(f"{group:<25}{weight:>15.2f}")

    print("\nCHAMPION(S)")

    for group in champions:
        print(f"* {group}")

    print("\nMATERIAL SUMMARY")

    for material, weight in material_totals.items():
        print(f"{material:<25}{weight:>15.2f}")

    print("\nCOLLECTION STATISTICS")

    print(f"Number of collections: {count}")
    print(f"Total weight:          {total:.2f} kg")
    print(f"Average collection:    {average:.2f} kg")
    print(f"Smallest collection:   {minimum:.2f} kg")
    print(f"Largest collection:    {maximum:.2f} kg")

    print("=" * 50)


# Receiving and validation for the user's specific period.
def run_analytics(records):

    engine = AnalyticsEngine(records)

    while True:

        try:
            start_week = int(input("Enter starting week (1-52): "))
            end_week = int(input("Enter ending week (1-52): "))

        except ValueError:
            print("Please enter whole numbers.")
            continue

        if FIRST_WEEK <= start_week <= end_week <= LAST_WEEK:
            break

        print("Invalid range. Use 1 to 52 in ascending order.")

    display_report(engine, start_week, end_week)


def main():

    records = {
        "R001": CollectionRecord("R001", "Eco Titans", "Paper", 30, 1),
        "R002": CollectionRecord("R002", "Eco Titans", "Glass", 20, 2),
        "R003": CollectionRecord("R003", "Green Falcons", "Plastic", 50, 2),
        "R004": CollectionRecord("R004", "Nature Crew", "Paper", 25, 3)
    }

    run_analytics(records)


if __name__ == "__main__":
    main()
