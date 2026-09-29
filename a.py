Tejeroflavor = input("Enter flavor of pizza (hawaiian/pepperoni/cheese/overload/cheese w/mushrooms): ").lower()

if Tejeroflavor == f"{Tejeroflavor}":
    print(f"You selected {Tejeroflavor} pizza.")

Tejerosize = input("Enter flavor of pizza (Small/Medium/Large/Piece): ").lower()
match Tejerosize:
    case "piece":
        price = 75
        print("Pizza Price:", price)
        print(f"Your order is {Tejeroflavor} pizza and the total will be:{price}")
        print("Thank you for ordering!")
    case "small":
        price = 250
        print("Pizza Price:", price)
        print(f"Your order is {Tejeroflavor} pizza and the total will be:{price}")
        print("Thank you for ordering!")
    case "medium":
        price = 350
        print("Pizza Price:", price)
        print(f"Your order is {Tejeroflavor} pizza and the total will be:{price}")
        print("Thank you for ordering!")
    case "large":
        price = 450
        print("Pizza Price:", price)
        print(f"Your order is {Tejeroflavor} pizza and the total will be:{price}")
        print("Thank you for ordering!")
    case _:
        print("Invalid input!")