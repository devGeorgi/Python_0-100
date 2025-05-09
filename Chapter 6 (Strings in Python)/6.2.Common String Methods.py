msg = "  Hello, World!  "

print(msg.strip())      # removes spaces from both ends
print(msg.lower())      # '  hello, world!  '
print(msg.upper())      # '  HELLO, WORLD!  '
print(msg.replace("World", "Python"))  # '  Hello, Python!  '
print(msg.startswith("Hello"))  # False (spaces at start)

name = "john smith"
print("\n" + name.title())  # "John Smith"