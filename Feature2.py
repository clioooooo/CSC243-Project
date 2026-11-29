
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
                # AI assistance with the if condition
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
        #AI assistance: didn't pass selected_records in the parameters
        weights = [record.weight for record in selected_records]

        count = len(weights)

        if count == 0:
            return 0, 0, 0, 0, 0

        total = sum(weights)
        average = total / count

        return count, total, average, min(weights), max(weights)


    # table rows and col (2 dimentioanl matrix)
    def build_material_matrix(self, selected_records):

        groups = []
        materials = []

        for record in selected_records:

            if record.group_name not in groups:
                groups.append(record.group_name)

            if record.material_type not in materials:
                materials.append(record.material_type)

        groups.sort()
        materials.sort()

        matrix = []

        for group in groups:
            row = [0 for material in materials]
            matrix.append(row)

        for record in selected_records:

            row_index = groups.index(record.group_name)
            column_index = materials.index(record.material_type)

            matrix[row_index][column_index] += record.weight

        return groups, materials, matrix

    # Calculate weekly weights and counts.
    def calculate_weekly_totals(self, selected_records, start_week, end_week):

        weekly_totals = {week: 0 for week in range(start_week, end_week + 1)}
        weekly_counts = {week: 0 for week in range(start_week, end_week + 1)}

        for record in selected_records:
            weekly_totals[record.week] += record.weight
            weekly_counts[record.week] += 1

        return weekly_totals, weekly_counts


class AnalyticsReport:

    def __init__(self, engine):
        self.__engine = engine

    # Display rows and columns as a table
    def display_material_matrix(self, selected_records):

        groups, materials, matrix = self.__engine.build_material_matrix(selected_records)

        if len(groups) == 0:
            print("No data available for the matrix.")
            return

        print("\nGROUP-MATERIAL MATRIX (kg)")

        print("-" * (25 + 15 * (len(materials) + 1)))

        print(f"{'Group':<25}", end="")

        for material in materials:
            print(f"{material:>15}", end="")

        print(f"{'Total':>15}")

        column_totals = [0 for material in materials]

        for i in range(len(groups)):

            print(f"{groups[i]:<25}", end="")

            for j in range(len(materials)):

                weight = matrix[i][j]

                print(f"{weight:>15.2f}", end="")

                column_totals[j] += weight

            print(f"{sum(matrix[i]):>15.2f}")
        #AI assistance ONLY for better formatting and presentation
        print("-" * (25 + 15 * (len(materials) + 1)))

        print(f"{'TOTAL':<25}", end="")

        for total in column_totals:
            print(f"{total:>15.2f}", end="")

        print(f"{sum(column_totals):>15.2f}")

    # weekly performance analysis
    def build_weekly_report(self, selected_records, start_week, end_week):

        totals, counts = self.__engine.calculate_weekly_totals(
            selected_records, start_week, end_week)

        active_weeks = [week for week in counts if counts[week] > 0]

        number_of_weeks = end_week - start_week + 1

        average = sum(totals.values()) / number_of_weeks
        #ai assistance for formatting presentation
        report = "\nWEEKLY PERFORMANCE INTELLIGENCE\n"
        report += "=" * 48 + "\n"
        report += f"Weeks {start_week} to {end_week}\n"
        report += f"{'Week':<10}{'Collections':>15}{'Weight (kg)':>18}\n"
        report += "-" * 43 + "\n"

        for week in range(start_week, end_week + 1):
                                #ai assistance ONLY for formatting presentation
            report += f"{week:<10}{counts[week]:>15}{totals[week]:>18.2f}\n"

        report += "-" * 43 + "\n"
        report += f"Active weeks: {len(active_weeks)} / {number_of_weeks}\n"
        report += f"Average per week: {average:.2f} kg\n"

        if len(active_weeks) == 0:
            report += "No peak week: no collections in this period.\n"

        else:
            highest = max(totals.values())

            peak_weeks = [week for week in active_weeks
                          if totals[week] == highest]

            report += f"Highest weekly weight: {highest:.2f} kg\n"
            report += "Peak week(s): "

            for week in peak_weeks:
                report += str(week) + " "

            report += "\n"

        return report

    # display the analysis
    def display_report(self, start_week, end_week):

        selected = self.__engine.select_period(start_week, end_week)

        if selected is None:
            print("Invalid week range.")
            return

        weekly_report = self.build_weekly_report(selected, start_week, end_week)

        print("\n" + "=" * 50)
        print("ECOQUEST 52 | RECYCLING ANALYTICS")
        print(f"Weeks {start_week} to {end_week}")
        print("=" * 50)

        if len(selected) == 0:
            print("No collections in this period.")
            print(weekly_report)
            return weekly_report

        group_totals, material_totals = self.__engine.calculate_totals(selected)

        ranking = self.__engine.rank_groups(group_totals)

        champions = self.__engine.find_champions(ranking)

        count, total, average, minimum, maximum = self.__engine.calculate_statistics(selected)

        print("\nGROUP LEADERBOARD")
        # AI assistance for display presentation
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

        self.display_material_matrix(selected)

        print("\nCOLLECTION STATISTICS")

        print(f"Number of collections: {count}")
        print(f"Total weight:          {total:.2f} kg")
        print(f"Average collection:    {average:.2f} kg")
        print(f"Smallest collection:   {minimum:.2f} kg")
        print(f"Largest collection:    {maximum:.2f} kg")

        print("=" * 50)
        print(weekly_report)
        return weekly_report


    # Export the weekly report without modifying collection records.
    def export_weekly_report(self, report):

        if report is None:
            print("No valid report to export.")
            return

        try:

            with open("weekly_report.txt", "w") as file:
                file.write(report)

        except Exception as error:
            print("Could not save the report:", error)

        else:
            print("Weekly report saved to weekly_report.txt.")


# Receiving and validation for the user's specific period.
def run_analytics(records):

    engine = AnalyticsEngine(records)
    reporter = AnalyticsReport(engine)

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


    report = reporter.display_report(start_week, end_week)

    choice = input("Export weekly report? (yes/no): ").strip().lower()

    while choice != "yes" and choice != "no":
        choice = input("Please enter yes or no: ").strip().lower()

    if choice == "yes":
        reporter.export_weekly_report(report)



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
