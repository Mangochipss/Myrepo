students = {}
number = int(input("Enter number of students: "))
for i in range (number):
    print("\nStudent", i + 1)
    name = input("Enter student name: ")
    gradel = float(input("Enter Grade 1: "))
    grade2 = float(input("Enter Grade 2: "))
    grade3 = float(input("Enter Grade 3: "))
    students[name] = (gradel, grade2, grade3)

print("\n===== STUDENT RECORDS =====")
highest = 0
namehighest = ""
tally = 0

for name, grades in students. items():
    average = sum(grades) / len(grades)
    print(name, *grades, "Average:", round (average, 2))

    if average > highest:
       highest = average
       namehighest = name

    for grade in grades:
      if grade < 75:
       tally += 1

print ("\n===== RESULTS =====")
print(f"Student {namehighest} got the highest average: {highest:.2f}")
print(f"There are {tally} grades which are below 75.")