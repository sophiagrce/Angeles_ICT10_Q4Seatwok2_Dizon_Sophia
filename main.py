class Classmate:
    def __init__(self, name, section, subject):
        self.name = name
        self.section = section
        self.subject = subject

    def introduce(self):
        print("I am " + self.name + " from " + self.section + ". I like " + self.subject)

classmates = []

for i in range(5):
    n = input("Name: ")
    s = input("Section: ")
    f = input("Subject: ")
    
    p = Classmate(n, s, f)
    classmates.append(p)
    p.introduce()

print("All Classmates")
for person in classmates:
    person.introduce()