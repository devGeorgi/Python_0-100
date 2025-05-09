names = ["alice", "BOB", " ChArLie "]

for name in names:
    name = name.strip().title()
    if name.startswith("A"):
        print(f"{name} starts with A")
    else:
        print(f"{name} doesn't start with A")
