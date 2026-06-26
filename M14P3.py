# Problem 3
# Student Class with Dictionary

class Student:

    def __init__(self, first, last, district, credits):

        self.first = first
        self.last = last
        self.district = district
        self.credits = credits

        self.tuition_rate = {
            "I":250,
            "O":500,
            "X":800,
            "G":250
        }

    def compute_tuition(self):
        rate = self.tuition_rate.get(self.district)
        return rate * self.credits

    def display(self):
        print("\nStudent:", self.first, self.last)
        print("District:", self.district)
        print("Credits:", self.credits)
        print("Tuition: $", self.compute_tuition())


# Main

student1 = Student("Emma","Lopez","I",12)
student2 = Student("Ryan","Smith","O",9)
student3 = Student("John","French","X",15)
student4 = Student("Lily","Young","G",6)

student1.display()
student2.display()
student3.display()
student4.display()