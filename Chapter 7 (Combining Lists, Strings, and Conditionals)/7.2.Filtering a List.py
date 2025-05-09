people = ["Anna", "John", "Amanda", "Steve"]

a_names = []
for person in people:
    if person.startswith("A"):
        a_names.append(person)

print(a_names)  # ['Anna', 'Amanda']
