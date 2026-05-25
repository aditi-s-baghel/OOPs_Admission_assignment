                      # Admission Assignment Using OOPs


class Students:
    def __init__(self,name,age,email,num):
        self.name = name
        self.age = age
        self.email = email
        self.num = num

    def display(self):
        print("Name:",self.name)
        print("Age:",self.age)
        print("Email:",self.email)
        print("Number:",self.num)

class Class10Admission(Students):
    def __init__(self, name, age, email, num):
        super().__init__(name, age, email, num)

    print("ADmission Successful")

class Class12Admission(Students):
    def __init__(self, name, age, email, num):
        super().__init__(name, age, email, num)

        if self.age >= 16:
            print("Admission Successful")

        else:
            print("Admission Failed")

print("Press 1 for Class 10th Admission")
print("Press 2 for Class 12th Admission")

choice = int(input("Enter your choice:"))

name = input("Tell your name:")
age = int(input("Tell your age:"))
email = input("Tell your e-mail:")
phone_no = int(input("Tell your number:"))

if choice == 1:
    student1 = Class10Admission(name,age,email,phone_no)
    student1.display()

if choice == 2:
    student1 = Class12Admission(name,age,email,phone_no)
    student1.display()





        