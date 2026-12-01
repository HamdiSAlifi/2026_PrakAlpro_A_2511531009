schedule = {
    "Monday": ["Algorithms", "Calculus"],
    "Tuesday": ["English"],
    "Wednesday": ["Algorithms", "Physics", "Discrete Math"],
    "Thursday": ["Physics", "Calculus"],
    "Friday": ["Discrete Math"],
}

hari_highest_mk = ""
count = 0 

for hari, mklist in schedule.items():
    if len(mklist) > count:
        count = len(mklist)
        hari_highest_mk = hari

print(f"Bussiest day: {hari_highest_mk} ({count} courses)")

# 6b
print()
search = input("Input nama mata kuliah: ")

countmk = 0
for mk_list in schedule.values():
    if search in mk_list:
        countmk += 1

print(f"{search}: {countmk} days")