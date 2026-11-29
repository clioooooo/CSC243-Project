
# ECOQUEST: Recycling Collection Tracker
# What-If Laboratory - Recycling Simulator
# Yara

from Collection import CollectionRecord
from Feature2 import AnalyticsEngine, FIRST_WEEK, LAST_WEEK
from Feature3 import GoalManager
from competition import EcoLeague

class ScenarioSimulator:
  
    def __init__(self, records, targets):
        self.__records = records
        self.__targets = targets

    # get the existing groups
    def get_groups(self):
        groups = set(self.__targets.keys())
        for record in self.__records.values():
            groups.add(record.group_name)
        groups = list(groups)
        groups.sort()
        return groups

    # create new objects so the original ones are not affected
    def copy_records(self):
        scenario = {}
        for ID, record in self.__records.items():
            scenario[ID] = CollectionRecord(record.ID, record.group_name, record.material_type, record.weight, record.week)
        return scenario

    # copy the targets into a separate dictionary
    def copy_targets(self):
        targets = {}
        for group, target in self.__targets.items():
            targets[group] = target
        return targets

    # create an ID that does not already exist
    def generate_scenario_ID(self, scenario):
        number = 1
        ID = "SIM" + str(number)
        while ID in scenario:
            number += 1
            ID = "SIM" + str(number)
        return ID

    # add a hypothetical collection to the copied records
    def create_scenario(self, group, material, weight, week):
        if group not in self.get_groups():
            return None
        if len(material.strip()) == 0:
            return None
        if not weight > 0 or weight - weight != 0:
            return None
        if not FIRST_WEEK <= week <= LAST_WEEK:
            return None
        scenario = self.copy_records()
        ID = self.generate_scenario_ID(scenario)
        scenario[ID] = CollectionRecord(ID, group, material.strip(), weight, week)
        return scenario

    # groups with equal weights have the same rank
    def get_rank(self, group, ranking):

        for name, weight in ranking:
          
            if name == group:
                rank = 1
                for other_group, other_weight in ranking:
                    if other_weight > weight:
                        rank += 1
                return rank

        return "-"

    # compare the weights and ranks before and after
    def compare_rankings(self, scenario, start_week, end_week):

        original_engine = AnalyticsEngine(self.__records)
        scenario_engine = AnalyticsEngine(scenario)
        original_selected = original_engine.select_period(start_week, end_week)
        scenario_selected = scenario_engine.select_period(start_week, end_week)
        original_totals, original_materials = original_engine.calculate_totals(original_selected)
        scenario_totals, scenario_materials = scenario_engine.calculate_totals(scenario_selected)
        original_ranking = original_engine.rank_groups(original_totals)
        scenario_ranking = scenario_engine.rank_groups(scenario_totals)

        results = []
        for group, weight in scenario_ranking:

            before = original_totals.get(group, 0)

            after = scenario_totals.get(group, 0)

            difference = after - before

            old_rank = self.get_rank(group, original_ranking)

            new_rank = self.get_rank(group, scenario_ranking)

            results.append((group, before, after, difference, old_rank, new_rank))

        return results

    # check how the simulation affects the targets
    def compare_goals(self, scenario, start_week, end_week):

        original_manager = GoalManager(self.__records, self.copy_targets())
        scenario_manager = GoalManager(scenario, self.copy_targets())
        original = original_manager.calculate_progress(start_week, end_week)
        simulated = scenario_manager.calculate_progress(start_week, end_week)

        old_progress = {}
        for group, target, collected, percentage, remaining, status in original:
            old_progress[group] = percentage
          
        results = []
        for group, target, collected, percentage, remaining, status in simulated:
            before = old_progress.get(group, 0)
            results.append((group, before, percentage,remaining, status))
        return results

    # check if any new awards would be earned
    def compare_awards(self, scenario, start_week, end_week):
        original_league = EcoLeague(
            self.__records, self.copy_targets())
        scenario_league = EcoLeague(
            scenario, self.copy_targets())
        original_awards = original_league.build_hall_of_fame(
            start_week, end_week)
        scenario_awards = scenario_league.build_hall_of_fame(
            start_week, end_week)

        groups = set(original_awards.keys())
        groups.update(scenario_awards.keys())

        results = {}

        for group in groups:

            before = set(original_awards.get(group, []))
            after = set(scenario_awards.get(group, []))
            earned = after.difference(before)
            lost = before.difference(after)
            results[group] = (earned, lost)

        return results

    # find the new materials without changing the original sets
    def find_new_materials(self, scenario, group, start_week, end_week):

        before = set()
        after = set()

        for record in self.__records.values():
          
            if record.group_name == group:

                if start_week <= record.week <= end_week:

                    before.add(record.material_type)

        for record in scenario.values():

            if record.group_name == group:

                if start_week <= record.week <= end_week:

                    after.add(record.material_type)

        # remove the materials that were already collected
        for material in before:
            after.discard(material)
        return after
 # display the simulated results
    def display_scenario(self, group, material, weight, week,
                         start_week, end_week):

        if not FIRST_WEEK <= start_week <= end_week <= LAST_WEEK:

            print("Invalid week range.")
            return

        if not start_week <= week <= end_week:

            print("The simulated week must be within the selected period.")
            return

        scenario = self.create_scenario(
            group, material, weight, week)

        if scenario is None:

            print("Invalid scenario.")
            return

        print("\n" + "=" * 80)
        print("ECOQUEST 52 | WHAT-IF LABORATORY")
        print("SIMULATION ONLY - NOT REAL RECORDS")
        print("=" * 80)

        print(f"\nGroup: {group}")
        print(f"Additional material: {material}")
        print(f"Additional weight: {weight:.2f} kg")
        print(f"Week: {week}")
        print(f"Selected period: Weeks {start_week} to {end_week}")

        rankings = self.compare_rankings(
            scenario, start_week, end_week)

        print("\nRANKING SIMULATION")

        print(f"{'Group':<22}{'Before':>10}{'After':>10}"
              f"{'Change':>10}{'Old rank':>10}{'New rank':>10}")

        print("-" * 72)

        for name, before, after, difference, old_rank, new_rank in rankings:

            print(f"{name:<22}{before:>10.2f}{after:>10.2f}"
                  f"{difference:>+10.2f}{old_rank:>10}{new_rank:>10}")

        goals = self.compare_goals(
            scenario, start_week, end_week)

        print("\nGOAL SIMULATION")

        if len(goals) == 0:
            print("No targets available.")

        for name, before, after, remaining, status in goals:

            print(f"\n{name}")

            print(f"Original progress: {before:.2f}%")

            print(f"Simulated progress: {after:.2f}%")

            print(f"Remaining weight: {remaining:.2f} kg")

            print(f"Status: {status}")

        awards = self.compare_awards(
            scenario, start_week, end_week)

        print("\nACHIEVEMENT SIMULATION")

        changes = False

        names = list(awards.keys())
        names.sort()

        for name in names:

            earned, lost = awards[name]

            if len(earned) > 0 or len(lost) > 0:

                changes = True

                print(f"\n{name}")

                for award in sorted(earned):
                    print(f"  + Would earn: {award}")

                for award in sorted(lost):
                    print(f"  - Would lose: {award}")

        if not changes:
            print("No changes to the awards.")

        new_materials = self.find_new_materials(
            scenario, group, start_week, end_week)

        print("\nMATERIAL DIVERSITY")

        if len(new_materials) == 0:
            print("No new material types.")

        else:

            for name in sorted(new_materials):
                print(f"New material type: {name}")

        print("\n" + "=" * 80)
        print("Simulation finished.")
        print("Original records and targets were not changed.")
        print("=" * 80)


# receive the information for the simulation
def run_simulator(records, targets):

    simulator = ScenarioSimulator(records, targets)

    groups = simulator.get_groups()

    if len(groups) == 0:

        print("No groups available.")
        return

    while True:

        print("\nWHAT-IF LABORATORY")
        print("1. Create a hypothetical collection")
        print("2. Return to main menu")

        choice = input("Choose an option: ").strip()

        if choice == "2":
            break

        if choice != "1":
            print("Invalid option.")
            continue

        for i in range(len(groups)):
            print(f"{i + 1}. {groups[i]}")

        try:

            number = int(input("Choose a group: "))

            if not 1 <= number <= len(groups):

                print("Invalid group number.")
                continue

            group = groups[number - 1]
            material = input("Additional material: ").strip()
            weight = float(input("Additional weight (kg): "))
            week = int(input("Simulated week (1-52): "))
            start_week = int(input("Starting week of analysis: "))
            end_week = int(input("Ending week of analysis: "))

        except ValueError:

            print("Invalid numerical input.")
            continue

        simulator.display_scenario(
            group, material, weight, week,
            start_week, end_week)


def main():
    records = {
        "R001": CollectionRecord("R001", "Eco Titans", "Paper", 30, 1),
        "R002": CollectionRecord("R002", "Eco Titans", "Glass", 20, 2),
        "R003": CollectionRecord("R003", "Green Falcons", "Plastic", 50, 2),
        "R004": CollectionRecord("R004", "Nature Crew", "Paper", 25, 3)}

    targets = {
        "Eco Titans": 80,
        "Green Falcons": 50,
        "Nature Crew": 20}

    run_simulator(records, targets)
  
if __name__ == "__main__":
    main()
