votes = ["Rina", "Bayu", "Sari", "Sari", "Rina", "Sari"]    # list number 9 from Table D1
count = {}
for name in votes:
    if name in count:
        count[name] = count[name] + 1
    else:
        count[name] = 1
print(count)
 
winner = ""
most = 0
for name, total in count.items():
    if total > most:
        winner = name
        most = total
print(winner, most)
