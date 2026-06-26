name = input("Enter your name: ")

def total(*marks):
    total_marks = sum(marks)
    return total_marks


def average(*marks):
    avg = sum(marks)/len(marks)
    return avg

sub = int(input("Enter the number of subjects you want to make the report card of: "))

subjects = {}

for i in range(sub):
    subject_name = input("Enter the name of the subject: ")
    marks = int(input(f"Enter the marks of {subject_name}: "))
    subjects[subject_name] = marks

print(f"Hello {name}! Here is your report card: ")

for subject_name, marks in subjects.items():
    print(f"{subject_name}:{marks}")

print(f"Your total marks are {total(*subjects.values())} and your average is {average(*subjects.values()):.2f}")
