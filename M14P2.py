# Problem 2
# Student Class

class Student:

    def __init__(self, first, last, district, credits):
        self.first = first
        self.last = last
        self.district = district
        self.credits = credits

    def compute_tuition(self):

        if self.district == "I":
            rate = 250
        else:
            rate = 500

        return rate * self.credits


# Main

student1 = Student("John", "Smith", "I", 12)

print("Student:", student1.first, student1.last)
print("District:", student1.district)
print("Credits:", student1.credits)
print("Tuition Owed: $", student1.compute_tuition())