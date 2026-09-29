TejerostudentL ={"Ana:": [90,85,82],
                 "Kirk:": [72,73,78]}

TejeroStudentsT ={"Ana:": (90,85,82),
                  "Kirk:": (72,73,78)}

for name, grade in TejerostudentL.items():
    print(name, *grade)