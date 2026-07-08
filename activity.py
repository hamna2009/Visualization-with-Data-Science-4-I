import matplotlib.pyplot as visual

bloodsugar_men = [135, 80, 90, 97, 123, 100, 99, 89, 130]
bloodsugar_women = [122, 87, 130, 139, 104, 85, 97, 88, 110]

type = [ bloodsugar_men, bloodsugar_women]
colors= ["blue", "pink"]
label= ["men", "women"]
bins = [80, 100, 125, 150]

visual.xlabel("Patients")
visual.ylabel("Sugar Level")
visual.hist(type, bins=bins, width=10, color=colors, label=label, orientation = "vertical")
visual.title("Blood-Sugar Level Survey")
visual.legend()
visual.show()