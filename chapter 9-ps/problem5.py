words = ["Monkey", "diya", "leta"]

with open("mfile.txt", "r") as f:
    content = f.read()

for word in words:
    contentNew= content.replace(word, "@" * len(word))

with open("mfile.txt", "w") as f:
    f.write(contentNew)