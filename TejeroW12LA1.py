Tejeroclassrecord = {"Liza": {"StudentID": "S001",
            "Grade": [90, 85, 86, 82, 83, 90, 92]
              },
               "Jeremy": {"StudentID": "S002",
                          "Grade": [ 72, 75, 69, 80, 84, 75, 85]
               }
               }

Tejerosearchfor = input("Enter a name to find: ")

if Tejerosearchfor in Tejeroclassrecord:

    Grade = Tejeroclassrecord[Tejerosearchfor]['Grade']

    tejeroavg = sum(Grade) / len(Grade)
    tejerohighest = max(Grade)
    tejerolowest = min(Grade)
    print()
    print("Student Found!")
    print(f"ID number: {Tejeroclassrecord[Tejerosearchfor]['StudentID']} ")
    print(f"Grade is: {Tejeroclassrecord[Tejerosearchfor]['Grade']} ")
    print(f"Grade average is: {tejeroavg:.2f}")
    print(f"Highest Grade is: {tejerohighest}")
    print(f"Lowest Grade is: {tejerolowest}")

else:
    print()
    print("Student not found.")