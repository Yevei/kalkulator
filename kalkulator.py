while True:
    print("Kalkulator")
    print("Let's begin")
    num1 = input("Skriv først nummer her eller x for å lukke programmet: ")
    if num1 == "x":
        print("Jobb er ferdig")
        break
    action = input(("Skriv hva vil du gjøre her (+, -, :, *, **, %): "))
    if action == "x":
        print("Jobb er ferdig")
        break
    num2 = input("Skriv andre nummer her: ")
    if num2 == "x":
        print("Jobb er ferdig")
        break
    num1 = float(num1)
    num2 = float(num2)
    if num1 != float and num1 != "x":
        print("ukjent value")
        break
    if num2 != float and num2 != "x":
        print("ukjent value")
        break
    if action == ":" and num2 == 0:
        print("Kan ikke deles med null")
    elif action == "**":
        print(num1, action, num2, "=", num1 ** num2)
    elif action == "+":
        print(num1, action, num2, "=", num1 + num2)
    elif action == "-":
        print(num1, action, num2, "=", num1 - num2)
    elif action == ":":
        print(num1, action, num2, "=", num1 / num2)
    elif action == "*":
        print(num1, action, num2, "=", num1 * num2)
    elif action == "%":
        print(num1, action, num2, "=", num1 / 100 * num2, "%")
    else:
        print("ukjent handling")
