Tejerostudents = {
    "Ana": 85,
    "Ben": 90,
    "Carlo": 78,
    "Diana": 95,
}
print("Student Grades")
print("----------------")
print("Ana:", Tejerostudents["Ana"])
print("Ben:", Tejerostudents["Ben"])

Tejerostudents["Ella"] = 88

Tejerostudents["Carlo"] = 82
Tejerostudents["Diana"] = 91
name1 = input("Enter student name: ")
grade1 = int(input("Enter grade: "))
Tejerostudents[name1] = grade1

print(Tejerostudents)
print("\nUpdated Student Grades")
print("-----------------------")
for name, grade in Tejerostudents.items():
 print(name, ":", grade)

 Tejerosearch = input("\nEnter student name to search: ")
if Tejerosearch in Tejerostudents:
    print(Tejerosearch, "has a grade of", Tejerostudents[Tejerosearch])
else:
    print("Student not found.")