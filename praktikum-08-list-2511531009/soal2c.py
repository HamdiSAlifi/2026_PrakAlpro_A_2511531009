notes = ["intro", "list", "tuple"]
shared = notes
my_copy = notes.copy()
shared[0] = "INTRO"
my_copy[1] = "LIST"
notes = ["new"]
print(notes)
print(shared)
print(my_copy)
print(shared == my_copy, shared is my_copy)