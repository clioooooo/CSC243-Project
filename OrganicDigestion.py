
# Organic Waste Processing
# Yara
# This feature is inspired by my original smart waste bin prototype. The original project explored intelligent waste management. In ECOQUEST, we adapt its scientific concept into a Python simulation. 
# Anaerobic digestion is the decomposition of organic matter by microorganisms in the absence of oxygen.
# This process produces biogas, mainly composed of methane and carbon dioxide, and a residual material called digestate.
# Our simplified mathematical model assumes that each day, a fraction of the remaining methane potential is released.
#Recursion is used to simulate this progressive production. Exponential and logarithmic calculations are used to analyze the production and estimate the required digestion time.
# The results are theoretical estimates unless the parameters are obtained from actual experimental measurements.

import math
import matplotlib.pyplot as plt


ORGANIC_MATERIALS = {"organic", "organic waste", "food waste"}

MAX_DAYS = 120


class OrganicDigestion:

    def __init__(self, record):

        self.__record = record

    # check whether the collected material is organic
    def is_organic(self):

        return self.__record.material_type.strip().lower() in ORGANIC_MATERIALS

    # calculate the mass of volatile solids in the organic waste
    def calculate_solids(self, solids):

        return self.__record.weight * solids / 100

    # calculate the theoretical maximum methane production
    def methane_potential(self, solids, methane_yield):

        return self.calculate_solids(solids) * methane_yield

    # recursively simulate methane production day after day
    # the base case is reached when no more days remain
    def simulate(self, remaining, rate, days):

        if days == 0:
            return []

        produced = remaining * rate / 100

        return [produced] + self.simulate(
            remaining - produced, rate, days - 1)

    # calculate the total methane produced using recursion
    def recursive_sum(self, production):

        if len(production) == 0:
            return 0

        return production[0] + self.recursive_sum(production[1:])

    # find the highest daily methane production recursively
    def recursive_maximum(self, production):

        if len(production) == 0:
            return 0

        if len(production) == 1:
            return production[0]

        maximum = self.recursive_maximum(production[1:])

        if production[0] > maximum:
            return production[0]

        else:
            return maximum

    # calculate the same total using a loop
    def iterative_sum(self, production):

        total = 0

        for produced in production:

            total += produced

        return total

    # calculate methane using the exponential mathematical model
    def mathematical_model(self, potential, rate, days):

        return potential * (1 - (1 - rate / 100) ** days)

    # calculate total biogas based on its methane percentage
    def calculate_biogas(self, methane, methane_content):

        return methane / (methane_content / 100)

    # calculate the theoretical number of days needed
    # to recover 90% of the maximum methane potential
    # using the logarithmic form of our digestion model
    def recovery_time(self, rate):

        if rate == 100:
            return 1

        days = math.log(0.1) / math.log(1 - rate / 100)

        return math.ceil(days)

    # readable representation of the organic collection
    def __str__(self):

        return (f"Collection ID: {self.__record.ID}\n"
                f"Group: {self.__record.group_name}\n"
                f"Week: {self.__record.week}\n"
                f"Recorded organic waste: {self.__record.weight:.2f} kg")

    # plot the cumulative methane production
    def plot_production(self, production, potential):

        cumulative = [0]

        for produced in production:

            cumulative.append(cumulative[-1] + produced)

        days = list(range(len(cumulative)))

        plt.figure(figsize=(8, 5))

        plt.plot(days, cumulative,
                 color="green",
                 marker="o",
                 label="Simulated methane")

        plt.plot(days, [potential] * len(days),
                 color="orange",
                 linestyle="--",
                 label="Theoretical potential")

        plt.xlabel("Digestion time (days)")
        plt.ylabel("Cumulative methane (m3)")
        plt.title("ECOQUEST - Organic Waste Anaerobic Digestion")

        plt.grid(True)
        plt.legend()

        try:

            plt.savefig("organic_digestion.png")

        except Exception as error:

            print("Could not save the graph:", error)

        else:

            print("Graph saved as organic_digestion.png.")

        plt.show()

    # plot the daily methane production
    def plot_daily_production(self, production):

        days = list(range(1, len(production) + 1))

        plt.figure(figsize=(8, 5))

        plt.bar(days, production, color="green")

        plt.xlabel("Digestion time (days)")
        plt.ylabel("Daily methane production (m3)")
        plt.title("ECOQUEST - Daily Methane Production")

        plt.grid(True)

        plt.show()

    # validate numerical inputs
    def read_number(self, message, minimum, maximum):

        while True:

            try:

                number = float(input(message))

            except ValueError:

                print("Please enter a valid number.")
                continue

            if minimum <= number <= maximum:
                return number

            print(f"Enter a value from {minimum} to {maximum}.")

    # validate the number of digestion days
    def read_days(self):

        while True:

            try:

                days = int(input("Digestion days (1-120): "))

            except ValueError:

                print("Please enter a whole number.")
                continue

            if 1 <= days <= MAX_DAYS:
                return days

            print("Invalid number of days.")

    # compare theoretical results with experimental measurements
    def compare_experiment(self, methane):

        measured = self.read_number(
            "Measured methane production (m3): ", 0, 1000000)

        difference = abs(methane - measured)

        print("\nEXPERIMENTAL COMPARISON")

        print(f"Simulated methane: {methane:.4f} m3")

        print(f"Measured methane: {measured:.4f} m3")

        print(f"Absolute difference: {difference:.4f} m3")

        if measured > 0:

            percentage = difference / measured * 100

            print(f"Relative difference: {percentage:.2f}%")

        else:

            print("Relative difference cannot be calculated for zero.")

        print("Measurements must use comparable experimental conditions.")

    # display the scientific analysis of the organic collection
    def display_analysis(self):

        if not self.is_organic():
            return

        if not 0 < self.__record.weight <= 1000000:

            print("Weight outside the simulation limits.")
            return

        print("\n" + "=" * 60)
        print("ECOQUEST 52 | ORGANIC WASTE ANALYSIS")
        print("ANAEROBIC DIGESTION SIMULATION")
        print("=" * 60)
        print(self)
        print("\nThis simulation is inspired by my original smart waste bin prototype.")
        print("Enter measured parameters or hypothetical assumptions.")

        solids = self.read_number("Volatile solids (% of wet mass): ", 0.01, 100)

        methane_yield = self.read_number("Methane potential (m3/kg volatile solids): ", 0.0001, 2)

        rate = self.read_number("Daily release fraction (%): ", 0.01, 100)

        methane_content = self.read_number("Methane content of biogas (%): ", 1, 100)

        days = self.read_days()

        potential = self.methane_potential(solids, methane_yield)

        production = self.simulate(potential, rate, days)

        methane = self.recursive_sum(production)

        highest = self.recursive_maximum(production)

        iterative = self.iterative_sum(production)

        biogas = self.calculate_biogas(methane, methane_content)

        mathematical = self.mathematical_model(potential, rate, days)

        recovery = methane / potential * 100

        remaining = max(0, potential - methane)

        average = methane / days

        print("\nDAILY METHANE PRODUCTION")

        print(f"{'Day':<10}{'Daily CH4 (m3)':>20}{'Total CH4 (m3)':>20}")

        print("-" * 50)

        cumulative = 0

        for i in range(len(production)):

            cumulative += production[i]

            print(f"{i + 1:<10}{production[i]:>20.4f}{cumulative:>20.4f}")

        print("\nSCIENTIFIC RESULTS")

        print(f"Organic waste: {self.__record.weight:.2f} kg")

        print(f"Volatile solids: {self.calculate_solids(solids):.2f} kg")

        print(f"Digestion period: {days} days")

        print(f"Theoretical methane potential: {potential:.4f} m3")

        print(f"Estimated methane: {methane:.4f} m3")

        print(f"Estimated biogas: {biogas:.4f} m3")

        print(f"Methane potential recovered: {recovery:.2f}%")

        print(f"Remaining methane potential: {remaining:.4f} m3")

        print(f"Average daily methane production: {average:.4f} m3")

        print(f"Highest daily methane production: {highest:.4f} m3")

        print(f"Estimated days to recover 90% of methane potential: "
              f"{self.recovery_time(rate)} days")

        print("\nCOMPARISON OF CALCULATION METHODS")

        print(f"Recursive result: {methane:.6f} m3")

        print(f"Iterative result: {iterative:.6f} m3")

        print(f"Exponential model result: {mathematical:.6f} m3")

        if round(methane, 6) == round(iterative, 6) and round(methane, 6) == round(mathematical, 6):

            print("All three calculations agree to 6 decimal places.")

        else:

            print("The calculations differ to 6 decimal places.")

        print("\nENVIRONMENTAL INTERPRETATION")

        print("Organic waste can potentially be converted into biogas.")

        print("Anaerobic digestion also produces digestate.")

        print("Digestate may be used as a fertilizer after appropriate assessment.")

        print("Its quantity and quality require additional measurements.")

        print("\nSimulation only. Original collection remains unchanged.")

        print("=" * 60)

        choice = input(
            "Compare with a real experimental measurement? (yes/no): "
        ).strip().lower()

        while choice != "yes" and choice != "no":
            choice = input("Please enter yes or no: ").strip().lower()
        if choice == "yes":
            self.compare_experiment(methane)
        choice = input(
            "Show scientific graphs? (yes/no): ").strip().lower()

        while choice != "yes" and choice != "no":
            choice = input("Please enter yes or no: ").strip().lower()

        if choice == "yes":
            self.plot_production(production, potential)
            self.plot_daily_production(production)


# offer the scientific simulation only when organic waste is detected
# this function is called after successfully adding a collection
def offer_organic_analysis(record):

    digestion = OrganicDigestion(record)

    if not digestion.is_organic():
        return

    print("\nOrganic waste detected!")
    print("Anaerobic digestion analysis is available for this material.")

    choice = input("Simulate biogas production? (yes/no): ").strip().lower()

    while choice != "yes" and choice != "no":
        choice = input("Please enter yes or no: ").strip().lower()

    if choice == "yes":
        digestion.display_analysis()
