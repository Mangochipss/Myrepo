Tejerostudents = {
    "Ana:": [90,85, 82],
    "Kirk:":[74,76,70],
    "Liza:": [89,71,83]
}

Tejerohighest = 0
Tejeronamehighest = ""
Tejerolowest = 100
TejeronameLowest = ""
Tejerotally = 0

for Tejeroname, Tejerograde in Tejerostudents.items():
    Tejeroaverage = sum(Tejerograde) / len(Tejerograde)
    print(Tejeroname, *Tejerograde, "Average:", Tejeroaverage )

    if Tejeroaverage > Tejerohighest:
        Tejerohighest = Tejeroaverage
        Tejeronamehighest = Tejeroname

    else:
        if Tejeroaverage < Tejerolowest:
            Tejerolowest = Tejeroaverage
            Tejeronamelowest = Tejeroname

    for g in Tejerograde:
        if g < 75:
            Tejerotally = Tejerotally + 1

print(f"Student {Tejeronamehighest} got the highest average: {Tejerohighest}")
print(f"Student {Tejeronamelowest} got the lowest average: {Tejerolowest}")
print(f"There are {Tejerotally} grades which are below 75.")
