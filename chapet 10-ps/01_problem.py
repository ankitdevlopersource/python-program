class Programmer:
    company = "Google"
    def __init__(self, name, salary, pin, vill):
        self.name = name
        self.salary = salary
        self.vill = vill
        self.pin = pin


p = Programmer("Ankit", 1500000, "Dopta", 805126)
m = Programmer("Mohit", 1500000, "Dopta", 805126)
print(p.name, p.salary, p.vill, p.pin, p.company)
print(m.name, m.salary, m.vill, m.pin, m.company)