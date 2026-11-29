
# ECOQUEST: Recycling Collection Tracker
# Visualization Studio
# Yara

import matplotlib.pyplot as plt

from Collection import CollectionRecord
from Feature2 import AnalyticsEngine, FIRST_WEEK, LAST_WEEK


class VisualizationStudio:

    def __init__(self, records, start_week, end_week):

        self.__engine = AnalyticsEngine(records)
        self.__start_week = start_week
        self.__end_week = end_week

        self.__selected = self.__engine.select_period(
            start_week, end_week)

    # check if there are collections in the selected weeks
    def has_data(self):

        if self.__selected is None:
            return False

        return len(self.__selected) > 0

    # save & display the graph
    def finish_chart(self, title, filename):

        plt.title(title + f"  Weeks {self.__start_week} to {self.__end_week}")

        try:
            plt.savefig(filename)

        except Exception as error:
            print("Could not save the graph:", error)

        else:
            print(f"Graph saved as {filename}")

        plt.show()

    # 1- evolution of recycling throughout the weeks
    def weekly_evolution(self):

        totals, counts = self.__engine.calculate_weekly_totals(
            self.__selected, self.__start_week, self.__end_week)

        weeks = list(totals.keys())
        weights = list(totals.values())

        plt.figure(figsize=(9, 5))

        plt.plot(weeks, weights, color="green",
                 marker="o", linewidth=2, label="Total weight")

        plt.xlabel("Week")
        plt.ylabel("Weight (kg)")

        plt.grid(True, linestyle="--", alpha=0.6)
        plt.legend()

        self.finish_chart("Weekly Recycling Evolution",
                          "weekly_evolution.png")

    # 2- compare the evolution of different groups
    def group_evolution(self):

        groups = set()

        for record in self.__selected:
            groups.add(record.group_name)

        groups = list(groups)
        groups.sort()

        weeks = list(range(self.__start_week, self.__end_week + 1))

        plt.figure(figsize=(10, 5))

        for group in groups:

            group_records = [record for record in self.__selected
                             if record.group_name == group]

            totals, counts = self.__engine.calculate_weekly_totals(
                group_records, self.__start_week, self.__end_week)

            weights = list(totals.values())

            plt.plot(weeks, weights, marker="o",
                     linewidth=2, label=group)

        plt.xlabel("Week")
        plt.ylabel("Weight (kg)")

        plt.grid(True, linestyle="--", alpha=0.6)
        plt.legend()

        self.finish_chart("Group Recycling Evolution",
                          "group_evolution.png")

    # 3-  ranking of groups with a bar chart
    def group_leaderboard(self):

        group_totals, material_totals = self.__engine.calculate_totals(
            self.__selected)

        ranking = self.__engine.rank_groups(group_totals)

        groups = [group for group, weight in ranking]

        weights = [weight for group, weight in ranking]

        colors = []

        highest = max(weights)

        # same color for all the groups that came first
        for weight in weights:

            if weight == highest:
                colors.append("green")

            else:
                colors.append("skyblue")

        plt.figure(figsize=(10, 5))

        plt.bar(groups, weights, color=colors,
                edgecolor="black", width=0.6)

        plt.xlabel("Groups")
        plt.ylabel("Weight (kg)")

        plt.grid(axis="y", linestyle="--", alpha=0.6)

        self.finish_chart("Recycling Leaderboard",
                          "group_leaderboard.png")

    # 4- total weight collected for each material
    def material_totals(self):

        group_totals, material_totals = self.__engine.calculate_totals(
            self.__selected)

        materials = list(material_totals.keys())
        weights = list(material_totals.values())

        plt.figure(figsize=(8, 5))

        plt.barh(materials, weights, color="teal",
                 edgecolor="black")

        plt.xlabel("Weight (kg)")
        plt.ylabel("Materials")

        plt.grid(axis="x", linestyle="--", alpha=0.6)

        self.finish_chart("Total Weight by Material",
                          "material_totals.png")

    # 5- distribution weights
    def weight_distribution(self):

        weights = [record.weight for record in self.__selected]

        plt.figure(figsize=(8, 5))

        plt.hist(weights, bins=5, color="orange",
                 edgecolor="black")

        plt.xlabel("Collection weight (kg)")
        plt.ylabel("Frequency")

        plt.grid(axis="y", linestyle="--", alpha=0.6)

        self.finish_chart("Collection Weight Distribution",
                          "weight_distribution.png")

    # 6- see when the collections happened and their weights
    def collection_patterns(self):

        weeks = [record.week for record in self.__selected]

        weights = [record.weight for record in self.__selected]

        plt.figure(figsize=(8, 5))

        plt.scatter(weeks, weights, color="crimson",
                    s=100, marker="o", edgecolor="black",
                    label="Collections")

        plt.xlabel("Week")
        plt.ylabel("Collection weight (kg)")

        plt.grid(True, linestyle="--", alpha=0.6)
        plt.legend()

        self.finish_chart("Recycling Collection Patterns",
                          "collection_patterns.png")

    # 7- percentage of each material in the total weight
    def material_proportions(self):

        group_totals, material_totals = self.__engine.calculate_totals(
            self.__selected)

        materials = list(material_totals.keys())
        weights = list(material_totals.values())

        plt.figure(figsize=(7, 7))

        plt.pie(weights, labels=materials,
                autopct="%1.1f%%", startangle=90)

        plt.legend()

        self.finish_chart("Material Proportions",
                          "material_proportions.png")


# let the user choose the weeks and the graph 
def run_visualization(records):

    while True:

        try:

            start_week = int(input("Enter starting week (1-52): "))

            end_week = int(input("Enter ending week (1-52): "))
        #AI recommendation
        except ValueError:
            print("Please enter whole numbers.")
            continue

        if FIRST_WEEK <= start_week <= end_week <= LAST_WEEK:
            break

        print("Invalid week range. Please try again.")

    studio = VisualizationStudio(records, start_week, end_week)

    if not studio.has_data():

        print("No collections available within this period.")
        return

    while True:

        print("\n" + "=" * 50)
        print("ECOQUEST 52 | VISUALIZATION STUDIO")
        print("=" * 50)

        print("1- Weekly recycling evolution")
        print("2- Group evolution")
        print("3- Group leaderboard")
        print("4- Material totals")
        print("5- Weight distribution")
        print("6- Collection patterns")
        print("7- Material proportions")
        print("8- Return to main menu")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            studio.weekly_evolution()

        elif choice == "2":
            studio.group_evolution()

        elif choice == "3":
            studio.group_leaderboard()

        elif choice == "4":
            studio.material_totals()

        elif choice == "5":
            studio.weight_distribution()

        elif choice == "6":
            studio.collection_patterns()

        elif choice == "7":
            studio.material_proportions()

        elif choice == "8":
            break

        else:
            print("Invalid option. Please try again.")


def main():

    records = {
        "R001": CollectionRecord("R001", "Eco Titans", "Paper", 30, 1),
        "R002": CollectionRecord("R002", "Eco Titans", "Glass", 20, 2),
        "R003": CollectionRecord("R003", "Green Falcons", "Plastic", 50, 2),
        "R004": CollectionRecord("R004", "Nature Crew", "Paper", 25, 3)
    }

    run_visualization(records)


if __name__ == "__main__":
    main()
