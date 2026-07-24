print("\n<========  🔢 CALCULATOR   ===========>")
while True:
    print("\n 🧮 MENU ")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    n = int(input("\nenter your choice : "))
    if n ==1:
        choice = "Addition selected"
    elif n == 2:
        choice = "Subtraction selected"
    elif n == 3:
        choice = "Multiplication selected"
    elif n == 4:
        choice = "Division selected"
    elif n == 5:
        choice = "Exit selected"
        print("🔐 Program Exit")
        break
    else:
        choice = " ❌ Invalid Choice "
        print(choice)
        continue
    print(choice)
    

    a = float(input("enter first number:"))
    b = float(input("enter second number:"))

    if n ==1:
        print("Sum : " , a+b)
    elif n == 2:
        print("Difference : " , a-b)
    elif n ==3:
        print("Product : " , a*b)
    elif n==4:
        if b == 0:
            print("🚫 Division by zero is not possible.")
        else:
            print("Quotient : " , a/b)
    else:
        print("No Result Found")

