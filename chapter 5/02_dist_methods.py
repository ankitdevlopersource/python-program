marks = {
    "Ankit": 100,
    "shubham": 75,
    "Rohan": 58,
    0: "Ankit"
}

# print(marks.items())
# print(marks.keys())
# print(marks.values())
# marks.update({"Ankit": 99, "Radhika": 100})
# print(marks)

print(marks.get("Ankit1")) # prints none
print(marks["Ankit1"]) # Returns an error
