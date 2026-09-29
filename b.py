while True:
 Tejeroitems = ["mango float", "tres leches", "Tiramissu", "Binignit"]
 Tejerodessert = input("Enter a dessert to choose from: ")
 found = False

 for list in Tejeroitems:
    if list.lower() == Tejerodessert.lower():
        found = True
        break

 if found:
     print("Dessert found!")
 else:
     print("Dessert not found.")

 again = input("Try again? (yes/no): ")

 if again.lower() == "yes":
     print("okay!")
 elif again.lower() == "no":
     print("Thank you! ")
     break
 else:
     print("Invalid Input")
     break