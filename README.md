# Feature 1 - Collection Management (Ali)
File: Feature1.py

Ali developed the core collection management system,
allowing users to add, edit, delete and search recycling
collection records.

The module uses a dictionary to associate unique collection
IDs with CollectionRecord objects.

The final implementation includes validation of collection
IDs, group names, material types, positive weights and
integer week numbers between 1 and 52.

Main functions:

- make_int()
- week_valid()
- weight_valid()
- text_valid()
- add_record()
- edit_record()
- delete_record()
- search_record()

Python concepts applied:

- Dictionaries and objects
- Conditional statements
- Boolean operators
- Functions and parameters
- Type conversion
- Input validation
- Membership testing


# Feature 2 - Recycling Analytics (Yara)
File: Feature2.py

Yara developed the central analytical engine of ECOQUEST 52
using the AnalyticsEngine and AnalyticsReport classes.

The system processes recycling records within an inclusive
week range and calculates total weights by group and material.

It ranks groups in descending order, identifies all tied
champions, calculates statistical summaries and constructs
two-dimensional group-material matrices.

It also generates weekly reports that can be exported
to a local text file.

Main methods:

- select_period()
- calculate_totals()
- rank_groups()
- find_champions()
- calculate_statistics()
- build_material_matrix()
- calculate_weekly_totals()
- display_report()
- export_weekly_report()

Python concepts applied:

- Object-oriented programming
- Encapsulation
- Nested loops
- Dictionaries
- Lists and tuples
- Two-dimensional lists
- Sorting
- Statistical calculations
- Multiple return values
- File writing
- Formatted output


# Feature 3 - Green Goals (Yara)
File: Feature3.py

Yara developed the GoalManager class to establish and
monitor recycling targets for different groups.

The system reuses the AnalyticsEngine to calculate collected
weights within a selected period.

It calculates achievement percentages, remaining weights
and achievement statuses.

It distinguishes between groups that have made no progress,
groups working toward their targets, groups that have
achieved their targets and groups that have exceeded them.

Main methods:

- get_groups()
- get_target()
- set_target()
- get_status()
- calculate_progress()

Python concepts applied:

- Classes and objects
- Object interaction
- Dictionaries and sets
- Arithmetic calculations
- Conditional statements
- Boolean expressions
- String formatting
- Input validation


#### Feature 4 - Weekly Comparison (Ali)
File: feature4.py

Ali developed the weekly comparison algorithm to evaluate
recycling performance between two selected weeks.

The algorithm identifies participating groups and calculates
their total collected weight during each selected week.

Groups without collections during one of the selected weeks
are assigned a weight of zero.

The system calculates the difference for each group and
the overall change in collected weight.

Main function:

- compare_weeks()

Python concepts applied:

- Nested loops
- Lists
- Dictionaries
- Membership testing
- Conditional statements
- Accumulators
- Arithmetic calculations
- Multiple return values


# 12.2. Supporting Modules
# Collection Data Model (Ali)
File: Collection.py

Ali developed the CollectionRecord class, which provides
the fundamental data structure used throughout ECOQUEST 52.

Each collection object contains:

- Collection ID
- Group name
- Material type
- Collected weight
- Collection week

The class initializes collection objects and allows their
attributes to be modified.

Main methods:

- __init__()
- change()

Python concepts applied:

- Classes and objects
- Constructors
- Object attributes
- Methods
- Object modification


#### Central Collection Management (Ali)
File: RecyclingTracker.py

Ali developed the RecyclingTracker class to centralize
the operational functionality of the application.

The class maintains the collection dictionary and connects
collection management, weekly comparison and persistent storage.

It allows main.py to access these features without
duplicating their processing algorithms.

Main methods:

- add_record()
- edit_record()
- delete_record()
- search_record()
- compare_records()
- save()
- load()

Python concepts applied:

- Object-oriented programming
- Modular programming
- Imports
- Dictionaries
- Function and method calls
- Return values


#### Save and Load (Ali)
File: saveLoad.py

Ali developed the local data storage functionality using JSON.

The final integrated implementation preserves collection
attributes and recycling targets between application sessions.

During loading, saved information is used to reconstruct
CollectionRecord objects.

Validation checks reject invalid saved information before
replacing the application's existing records.

Main functions:

- save()
- load()

Python concepts applied:

- File handling
- JSON
- Dictionaries
- Object reconstruction
- Exception handling
- Data validation
- Reading and writing files


### 12.3. Additional Features

#### Visualization Studio (Yara)
File: visualization.py

Yara developed the VisualizationStudio class to transform
numerical recycling information into graphical representations.

Seven visualizations are available:

1. Weekly recycling evolution.
2. Individual group evolution.
3. Group leaderboard.
4. Material totals.
5. Collection weight distribution.
6. Collection patterns.
7. Material proportions.

The module reuses the analytics engine to prepare data
and uses Matplotlib to generate statistical graphs.

Python concepts applied:

- Matplotlib
- Line charts
- Bar charts
- Histograms
- Scatter plots
- Pie charts
- Lists and dictionaries
- Object interaction
- Data preparation
- Graph exporting


#### EcoLeague (Yara)
File: competition.py

Yara developed the EcoLeague class to introduce an
environmental competition system.

Groups receive achievements based on recycling performance,
material diversity, target achievement, consistency and
improvement.

The module combines achievements into a Hall of Fame and
identifies the most successful groups.

Main methods:

- find_winners()
- period_champions()
- weekly_champions()
- diversity_champions()
- goal_achievers()
- longest_streak()
- consistency_masters()
- comeback_champions()
- build_hall_of_fame()
- rank_achievements()

Python concepts applied:

- Classes and object interaction
- Dictionaries and sets
- Nested loops
- Counters
- Conditional statements
- Ranking algorithms
- Function reuse


# Material Fingerprint (Yara)
File: material_lab.py

Yara developed the MaterialFingerprint class to apply
mathematical set theory to recycling collection profiles.

The system compares the materials collected by two groups
and identifies their similarities and differences.

It calculates material diversity and similarity percentages.

Main methods:

- get_materials()
- compare_materials()
- calculate_diversity()
- calculate_similarity()

Python concepts applied:

- Sets
- Union
- Intersection
- Difference
- Symmetric difference
- Subsets and supersets
- Membership testing
- Mathematical calculations

# What-If Simulator (Yara)
File: simulator.py

Yara developed the ScenarioSimulator class to investigate
hypothetical recycling scenarios.

The simulator creates independent copies of collection
objects and targets before introducing a hypothetical
collection.

It evaluates how the additional collection would affect
rankings, target progress, environmental achievements
and material diversity.

Actual collection records remain unchanged.

Main methods:

- copy_records()
- copy_targets()
- generate_scenario_ID()
- create_scenario()
- get_rank()
- compare_rankings()
- compare_goals()
- compare_awards()
- find_new_materials()

Python concepts applied:

- Object copying
- Object references
- Aliasing
- Dictionaries
- Lists and tuples
- Sets
- Object interaction
- Comparative calculations


# EcoStory (Yara)
File: Insights.py

Yara developed the EcoStory class to convert numerical
recycling results into readable environmental reports.

The system identifies leading groups, dominant materials,
target achievements, weekly improvements and opportunities
for increasing material diversity.

Reports are generated through programmed Python rules
rather than an external artificial intelligence model.

The reports can also be exported to a text file.

Main methods:

- format_names()
- find_growth()
- material_recommendations()
- build_story()
- export_story()

Python concepts applied:

- String manipulation
- String slicing
- String formatting
- Conditional statements
- Lists
- Dictionaries
- Sets
- File writing
- Exception handling


# Organic Waste Scientific Simulation (Yara)
File: OrganicDigestion.py

Yara adapted an original smart waste bin prototype into
a scientific simulation of anaerobic digestion.

The system estimates methane and biogas production from
organic waste using mathematical and biological parameters.

Three calculation approaches are compared:

- Recursive calculation
- Iterative calculation
- Exponential mathematical modeling

Logarithmic calculations estimate the time required to
recover 90% of the theoretical methane potential.

The feature also generates scientific graphs and allows
comparison with experimental measurements.

Main methods:

- is_organic()
- calculate_solids()
- methane_potential()
- simulate()
- recursive_sum()
- recursive_maximum()
- iterative_sum()
- mathematical_model()
- calculate_biogas()
- recovery_time()
- plot_production()
- plot_daily_production()
- compare_experiment()
- display_analysis()

Main integration function:

- offer_organic_analysis()

Python concepts applied:

- Recursion
- Base cases and recursive cases
- Recursive summation
- Recursive maximum
- Iteration
- Exponential calculations
- Logarithmic calculations
- Mathematical functions
- Encapsulation
- Object representation
- Lists and slicing
- Scientific visualization
- Input validation


# 12.4. Final Application Integration (Yara)
File: main.py

Yara developed the final interactive menu connecting
all operational, analytical and scientific modules.

The main program initializes sample records and targets,
receives user inputs and calls the appropriate functions
and methods.

It connects all 13 supporting Python files into a single
application with 15 main menu options.

Calculations and data processing remain in their
respective modules to avoid unnecessary duplication.

Python concepts applied:

- Modular programming
- Imports
- Function calls
- Object creation
- While loops
- Conditional statements
- Input and output
- Exception handling
- Main function


Shared Responsibilities:
- Project planning and architecture.
- Establishing the shared collection data structure.
- Connecting operational and analytical modules.
- Reviewing and correcting programming errors.
- Testing the application.
- GitHub collaboration and version control.
- Project documentation and submission preparation.

Ali's operational modules provide the foundation for
storing, managing and retrieving collection information.

Yara's analytical modules transform this information
into statistical, mathematical, visual and scientific
results.

Integration corrections and AI-assisted changes are
documented separately in AI_USE.md.

