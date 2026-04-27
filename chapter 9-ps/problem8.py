with open("thar.txt") as f:
    content = f.read()

with open ("thar_copy.txt", "w") as f:
    f.write(content)