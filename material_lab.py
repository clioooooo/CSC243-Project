
# ECOQUEST: Recycling Collection Tracker
# Material Fingerprint - Set Theory
# Yara

from Collection import CollectionRecord
from Feature2 import AnalyticsEngine, FIRST_WEEK, LAST_WEEK


class MaterialFingerprint:

    def __init__(self, records):

        self.__records = records
        self.__engine = AnalyticsEngine(records)

    # get all the groups without repeating them
    def get_groups(self):

        groups = set()

        for record in self.__records.values():
            groups.add(record.group_name)

        groups = list(groups)
        groups.sort()

        return groups

    # get the different materials collected by a group
    def get_materials(self, group, selected):

        materials = set()

        for record in selected:

            if record.group_name == group:
                materials.add(record.material_type)

        return materials

    # compare the material sets of 2 groups
    def compare_materials(self, group1, group2, start_week, end_week):

        selected = self.__engine.select_period(
            start_week, end_week)

        if selected is None:
            return None

        groups = self.get_groups()

        if group1 not in groups or group2 not in groups:
            return None

        if group1 == group2:
            return None

        A = self.get_materials(group1, selected)
        B = self.get_materials(group2, selected)

        results = {}

        results["Group 1"] = A
        results["Group 2"] = B
        
        results["Union"] = A.union(B)

        results["Intersection"] = A.intersection(B)

        results["Only Group 1"] = A.difference(B)

        results["Only Group 2"] = B.difference(A)

        results["Symmetric difference"] = A.symmetric_difference(B)

        results["Subset"] = A.issubset(B)

        results["Superset"] = B.issubset(A)

        return results

    # count the number of different materials for each group
    def calculate_diversity(self, selected):

        diversity = {}

        for group in self.get_groups():

            materials = self.get_materials(group, selected)

            diversity[group] = len(materials)

        return self.__engine.rank_groups(diversity)

    # calculate the percentage of shared materials 
    def calculate_similarity(self, A, B):

        common = A.intersection(B)
        total = A.union(B)

        if len(total) == 0:
            return 0

        return len(common) / len(total) * 100

    # display the materials in alphabetical order : ai suggested
    def display_materials(self, materials):

        if len(materials) == 0:
            print("None")
            return

        names = list(materials)
        names.sort()

        for name in names:
            print(f"  - {name}")

    # show the set operations and comparison
    def display_comparison(self, group1, group2, start_week, end_week):

        results = self.compare_materials(group1, group2, start_week, end_week)

        if results is None:
            print("Invalid comparison.")
            return

        A = results["Group 1"]
        B = results["Group 2"]
        #AI display assistance
        print("\n" + "=" * 60)
        print("ECOQUEST 52 | MATERIAL FINGERPRINT")
        print(f"Weeks {start_week} to {end_week}")
        print("=" * 60)

        print(f"\n{group1} collected {len(A)} material type(s):")
        self.display_materials(A)

        print(f"\n{group2} collected {len(B)} material type(s):")
        self.display_materials(B)

        print("\nUNION - All materials collected")
        self.display_materials(results["Union"])

        print("\nINTERSECTION - Materials collected by both")
        self.display_materials(results["Intersection"])

        print(f"\nDIFFERENCE - Materials only collected by {group1}")
        self.display_materials(results["Only Group 1"])

        print(f"\nDIFFERENCE - Materials only collected by {group2}")
        self.display_materials(results["Only Group 2"])

        print("\nSYMMETRIC DIFFERENCE - Materials not shared")
        self.display_materials(results["Symmetric difference"])

        print("\nSUBSET AND SUPERSET")

        print(f"Is {group1} a subset of {group2}? {results['Subset']}")

        print(f"Is {group1} a superset of {group2}? {results['Superset']}")

        if len(A.union(B)) == 0:

            print("\nSimilarity: unavailable, neither group collected materials.")

        else:

            similarity = self.calculate_similarity(A, B)

            print(f"\nMaterial similarity: {similarity:.2f}%")

        if len(A) == 0 or len(B) == 0:
            print("Note: at least one group has no collections in this period.")

        print("\nMATERIAL RECOMMENDATIONS")

        print(f"\nMaterials {group1} could start collecting:")

        self.display_materials(B.difference(A))

        print(f"\nMaterials {group2} could start collecting:")

        self.display_materials(A.difference(B))

        selected = self.__engine.select_period(
            start_week, end_week)

        ranking = self.calculate_diversity(selected)

        print("\nMATERIAL DIVERSITY RANKING")
        #ai display assistance
        print(f"{'Group':<25}{'Material types':>15}")

        print("-" * 40)

        for group, count in ranking:

            print(f"{group:<25}{count:>15}")

        print("=" * 60)


# let the user choose 2 groups and the week range
def run_material_lab(records):

    lab = MaterialFingerprint(records)

    groups = lab.get_groups()

    if len(groups) < 2:
        print("At least 2 groups are needed.")
        return

    while True:

        print("\nAVAILABLE GROUPS")

        for i in range(len(groups)):
            print(f"{i + 1}. {groups[i]}")

        try:

            number1 = int(input("Choose the first group: "))
            number2 = int(input("Choose the second group: "))

        except ValueError:
            print("Please enter whole numbers.")
            continue

        if not 1 <= number1 <= len(groups):
            print("Invalid first group.")
            continue

        if not 1 <= number2 <= len(groups):
            print("Invalid second group.")
            continue

        if number1 == number2:
            print("Please choose 2 different groups.")
            continue

        group1 = groups[number1 - 1]
        group2 = groups[number2 - 1]

        break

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

    lab.display_comparison(
        group1, group2, start_week, end_week)


def main():

    records = {
        "R001": CollectionRecord("R001", "Eco Titans", "Paper", 30, 1),
        "R002": CollectionRecord("R002", "Eco Titans", "Glass", 20, 2),
        "R003": CollectionRecord("R003", "Green Falcons", "Paper", 50, 2),
        "R004": CollectionRecord("R004", "Nature Crew", "Paper", 25, 3),
        "R005": CollectionRecord("R005", "Green Falcons", "Plastic", 15, 3),
        "R006": CollectionRecord("R006", "Eco Titans", "Metal", 10, 3),
        "R007": CollectionRecord("R007", "Eco Titans", "Plastic", 20, 3),
        "R008": CollectionRecord("R008", "Green Falcons", "Cardboard", 30, 3)
    }

    run_material_lab(records)


if __name__ == "__main__":
    main()
