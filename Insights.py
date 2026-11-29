# new class: EcoStory for environmental insights. AI suggested class
# Yara

from Collection import CollectionRecord
from Feature2 import AnalyticsEngine, FIRST_WEEK, LAST_WEEK
from Feature3 import GoalManager
from competition import EcoLeague


class EcoStory:

    def __init__(self, records, targets):
        self.__engine = AnalyticsEngine(records)
        self.__goals = GoalManager(records, targets)
        self.__league = EcoLeague(records, targets)

    def format_names(self, names):
        text = ""
        for name in names:
            text += name + ", "
        return text[:-2]

    # find the strongest increase between consecutive weeks
    def find_growth(self, totals, start_week, end_week):
        highest = 0
        periods = []

        for week in range(start_week + 1, end_week + 1):
            difference = totals[week] - totals[week - 1]
            if difference > highest:
                highest = difference
                periods = [(week - 1, week)]
            elif difference == highest and difference > 0:
                periods.append((week - 1, week))
        return highest, periods

    # recommendations based on materials collected by other groups
    def material_recommendations(self, selected):
        profiles = {}
        all_materials = set()
        for record in selected:
            group = record.group_name
            material = record.material_type
          
            if group not in profiles:
                profiles[group] = set()
              
            profiles[group].add(material)
            all_materials.add(material)

        recommendations = {}

        for group in profiles:
            missing = list(all_materials.difference(profiles[group]))
            missing.sort()
          
            if len(missing) > 0:
                recommendations[group] = missing
              
        return recommendations

    # turn the calculated results into a story
    def build_story(self, start_week, end_week):

        selected = self.__engine.select_period(start_week, end_week)

        if selected is None:
            return None

        report = "\n" + "=" * 60 + "\n"
        report += "ECOQUEST 52 | ECOSTORY\n"
        report += f"Weeks {start_week} to {end_week}\n"
        report += "=" * 60 + "\n"

        if len(selected) == 0:
            report += "No collections in this period.\n"
            report += "Not enough data to identify champions or trends.\n"
            return report

        group_totals, material_totals = self.__engine.calculate_totals(selected)
        total = sum(group_totals.values())
        report += "\n1. RECYCLING PERFORMANCE\n"
        report += f"A total of {total:.2f} kg was collected.\n"
        ranking = self.__engine.rank_groups(group_totals)
        champions = self.__engine.find_champions(ranking)
        report += f"Leading group(s): {self.format_names(champions)}\n"
        report += f"Highest group weight: {ranking[0][1]:.2f} kg\n"
        report += " \n \n MATERIAL INSIGHTS\n"
        material_ranking = self.__engine.rank_groups(material_totals)
        dominant = self.__engine.find_champions(material_ranking)
        percentage = material_ranking[0][1] / total * 100
        report += f"Dominant material(s): {self.format_names(dominant)}\n"
        report += f"Each represents {percentage:.2f}% of the total weight.\n"
        diverse = self.__league.diversity_champions(selected)
        report += f"Most diverse group(s): {self.format_names(diverse)}\n"
        report += "\n \n \n TARGET INSIGHTS\n"
        progress = self.__goals.calculate_progress(start_week, end_week)

        achieved = 0

        for group, target, collected, percentage, remaining, status in progress:
            if collected >= target:
                achieved += 1
                report += f"{group} achieved its target.\n"
            else:
                report += f"{group} needs another {remaining:.2f} kg.\n"

        if len(progress) == 0:
            report += "No targets have been set.\n"
        else:
            report += f"Targets achieved: {achieved}/{len(progress)}\n"
        report += "\n \n \n \n. WEEKLY GROWTH\n"

        totals, counts = self.__engine.calculate_weekly_totals(
            selected, start_week, end_week)

        highest, periods = self.find_growth(totals, start_week, end_week)

        if start_week == end_week:
            report += "Select at least 2 weeks to compare growth.\n"

        elif len(periods) == 0:
            report += "No positive weekly increase was recorded.\n"

        else:

            report += f"Largest weekly increase: {highest:.2f} kg\n"

            for first, second in periods:
                report += f"From week {first} to week {second}.\n"

        report += "\n5. MATERIAL RECOMMENDATIONS\n"

        recommendations = self.material_recommendations(selected)

        if len(recommendations) == 0:
            report += "All active groups collected the same material types.\n"
        else:
            for group, materials in recommendations.items():
                report += f"{group} could explore: {self.format_names(materials)}.\n"
        report += "\n" + "=" * 60 + "\n"

        return report

    # save the story in a separate text file
    def export_story(self, report):
        if report is None:
            return
        try:
            with open("eco_story.txt", "w") as file:
                file.write(report)
        except Exception as error:
            print("Could not save the report:", error)
        else:
            print("Report saved as eco_story.txt.")


# receive the selected weeks from the user
def run_insights(records, targets):
    story = EcoStory(records, targets)
    while True:
        try:
            start_week = int(input("Enter starting week (1-52): "))
            end_week = int(input("Enter ending week (1-52): "))
        except ValueError:
            print("Please enter whole numbers.")
            continue
        if FIRST_WEEK <= start_week <= end_week <= LAST_WEEK:
            break
        print("Invalid week range. Please try again.")
    report = story.build_story(start_week, end_week)
    print(report)
    choice = input("Save EcoStory report? (yes/no): ").strip().lower()
    while choice != "yes" and choice != "no":
        choice = input("Please enter yes or no: ").strip().lower()
    if choice == "yes":
        story.export_story(report)

def main():
    records = {"R001": CollectionRecord("R001", "Eco Titans", "Paper", 30, 1),
        "R002": CollectionRecord("R002", "Eco Titans", "Glass", 20, 2),
        "R003": CollectionRecord("R003", "Green Falcons", "Plastic", 50, 2),
        "R004": CollectionRecord("R004", "Nature Crew", "Paper", 25, 3)}
    targets = {"Eco Titans": 80, "Green Falcons": 50, "Nature Crew": 20}
    run_insights(records, targets)

if __name__ == "__main__":
    main()
