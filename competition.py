
# ECOQUEST: Recycling Collection Tracker
# EcoLeague - Competition and Achievements
# Yara

from Collection import CollectionRecord
from Feature2 import AnalyticsEngine, FIRST_WEEK, LAST_WEEK
from Feature3 import GoalManager


class EcoLeague:

    def __init__(self, records, targets):

        self.__records = records
        self.__engine = AnalyticsEngine(records)
        self.__goals = GoalManager(records, targets)

    # find the winners without excluding groups that tied
    def find_winners(self, totals):

        if len(totals) == 0:
            return []

        if max(totals.values()) <= 0:
            return []

        ranking = self.__engine.rank_groups(totals)

        return self.__engine.find_champions(ranking)

    # find the champions of the selected period
    def period_champions(self, selected):

        group_totals, material_totals = self.__engine.calculate_totals(
            selected)

        return self.find_winners(group_totals)

    # find the winners of each week
    def weekly_champions(self, selected, start_week, end_week):

        champions = {}

        for week in range(start_week, end_week + 1):

            weekly_records = [record for record in selected
                              if record.week == week]

            champions[week] = self.period_champions(weekly_records)

        return champions

    # count the different materials collected by each group
    def diversity_champions(self, selected):

        materials = {}

        for record in selected:

            group = record.group_name

            if group not in materials:
                materials[group] = set()

            materials[group].add(record.material_type)

        diversity = {}

        for group in materials:
            diversity[group] = len(materials[group])

        return self.find_winners(diversity)

    # groups that reached or exceeded their target
    def goal_achievers(self, start_week, end_week):

        progress = self.__goals.calculate_progress(start_week, end_week)
        achievers = []
        for group, target, collected, percentage, remaining, status in progress:
            if collected >= target:
                achievers.append(group)
        return achievers

    # count the longest number of consecutive active weeks
    def longest_streak(self, active_weeks, start_week, end_week):
        current = 0
        longest = 0
        for week in range(start_week, end_week + 1):

            if week in active_weeks:
                current += 1
                if current > longest:
                    longest = current
            else:
                current = 0

        return longest

    # reward groups that recycled for at least 3 weeks in a row
    def consistency_masters(self, selected, start_week, end_week):

        active_weeks = {}

        for record in selected:

            group = record.group_name

            if group not in active_weeks:
                active_weeks[group] = set()

            active_weeks[group].add(record.week)

        winners = []

        for group in active_weeks:
            streak = self.longest_streak(active_weeks[group], start_week, end_week)
            if streak >= 3:
                winners.append(group)
        winners.sort()
        return winners

    # compare the period to the previous period of the same len
    def comeback_champions(self, selected, start_week, end_week):

        duration = end_week - start_week + 1

        previous_start = start_week - duration
        previous_end = start_week - 1

        if previous_start < FIRST_WEEK:
            return []

        previous = self.__engine.select_period(previous_start, previous_end)

        current_totals, current_materials = self.__engine.calculate_totals(selected)

        previous_totals, previous_materials = self.__engine.calculate_totals(previous)

        improvements = {}

        for group in current_totals:
            difference = current_totals[group] - previous_totals.get(group, 0)
            if difference > 0:
                improvements[group] = difference
        return self.find_winners(improvements)

    # put the awards under the name of each group
    def assign_awards(self, awards, winners, title):
        
        for group in winners:

            if group not in awards:
                awards[group] = []

            awards[group].append(title)

    # collect all achievements in one dictionary
    def build_hall_of_fame(self, start_week, end_week):

        selected = self.__engine.select_period(
            start_week, end_week)

        if selected is None:
            return None
        awards = {}
        if len(selected) == 0:
            return awards
            
        self.assign_awards(awards, self.period_champions(selected), "Eco Titan")
        self.assign_awards(awards, self.diversity_champions(selected),"Diversity Champion")
        self.assign_awards(awards, self.goal_achievers(start_week, end_week),"Goal Achiever")
        self.assign_awards(awards, self.consistency_masters(selected, start_week, end_week),"Consistency Master")
        self.assign_awards(awards, self.comeback_champions(selected, start_week, end_week),"Comeback Champion")
        weekly = self.weekly_champions(selected, start_week, end_week)

        for week, winners in weekly.items():

            self.assign_awards(awards, winners, f"Weekly Champion - Week {week}")

        return awards

    # rank the groups according to their number of awards
    def rank_achievements(self, awards):

        scores = {}
        for group in awards:
            scores[group] = len(awards[group])
        return self.__engine.rank_groups(scores)

    # display the final results of the competition
    def display_hall_of_fame(self, start_week, end_week):

        awards = self.build_hall_of_fame(start_week, end_week)

        if awards is None:
            print("Invalid week range.")
            return

        print("\n" + "=" * 60)
        print("ECOQUEST 52 | ECOLEAGUE HALL OF FAME")
        print(f"Weeks {start_week} to {end_week}")
        print("=" * 60)

        if len(awards) == 0:
            print("No achievements during this period.")
            return

        ranking = self.rank_achievements(awards)

        champions = self.__engine.find_champions(ranking)

        for group, score in ranking:

            print(f"\n{group.upper()}")
            print(f"Number of awards: {score}")
            
        #AI assistance in display presentation
            for award in awards[group]:
                print(f"  * {award}")
        print("\n" + "=" * 60)
        print("SUSTAINABILITY CHAMPION(S)")

        for group in champions:

            print(f">>> {group} <<<")

        duration = end_week - start_week + 1

        if start_week - duration < FIRST_WEEK:

            print("\nComeback award unavailable: no full previous period.")

        print("=" * 60)


# receive the week range from the user
def run_competition(records, targets):

    league = EcoLeague(records, targets)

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
    league.display_hall_of_fame(start_week, end_week)


def main():

    records = {
        "R001": CollectionRecord("R001", "Eco Titans", "Paper", 30, 1),
        "R002": CollectionRecord("R002", "Eco Titans", "Glass", 20, 2),
        "R003": CollectionRecord("R003", "Green Falcons", "Plastic", 50, 2),
        "R004": CollectionRecord("R004", "Nature Crew", "Paper", 25, 3)
    }

    targets = {
        "Eco Titans": 80,
        "Green Falcons": 50,
        "Nature Crew": 20
    }

    run_competition(records, targets)


if __name__ == "__main__":
    main()
