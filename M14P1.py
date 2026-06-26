# Problem 1
# Employee Class

class Employee:

    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = first + "." + last + "@company.com"

    def bonus(self, rate):
        return self.pay * rate

#main
emp1 = Employee("Frank", "Alvino", 60000)

print("Email:", emp1.email)
print("First Name:", emp1.first)
print("Last Name:", emp1.last)
print("Salary:", emp1.pay)

rate = float(input("\nEnter bonus rate: "))

print("Bonus: $", emp1.bonus(rate))