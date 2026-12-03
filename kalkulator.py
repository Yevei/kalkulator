
print("Kalkulator")
print("Let's begin")

while True:
    num1 = input("Skriv først nummer her eller x for å lukke programmet: ")
    if num1 == "x":
        print("Jobb er ferdig")
        break
    num1_1 = float(num1)
    while True:
        action = input("Skriv hva vil du gjøre her (+, -, :, *, **, %): ")
        if action == "x":
            print("Jobb er ferdig")
            break
        num2 = input("Skriv andre nummer her: ")
        if num2 == "x":
            print("Jobb er ferdig")
            break
        num2_1 = float(num2)
        if action == ":" and num2_1 == 0:
            print("Kan ikke deles med null")
        elif action == "**":
            svar = num1_1 ** num2_1 
            print(num1, action, num2, "=", svar)
        elif action == "+":
            svar = num1_1 + num2_1
            print(num1, action, num2, "=", svar)
        elif action == "-":
            svar = num1_1 - num2_1
            print(num1, action, num2, "=", svar)
        elif action == ":":
            svar = num1_1 / num2_1
            print(num1, action, num2, "=", svar)
        elif action == "*":
            svar = num1_1 * num2_1
            print(num1, action, num2, "=", svar)
        elif action == "%":
            svar = num1_1 / 100 * num2_1
            print(num1, action, num2, "=", svar, "%")
        else:
            print("ukjent handling") 
        print(svar)
        num1_1 = svar






    """
    num1_1 = float(num1)
    action = input("Skriv hva vil du gjøre her (+, -, :, *, **, %): ")
    if action == "x":
        print("Jobb er ferdig")
        break
    num2 = input("Skriv andre nummer her: ")
    if num2 == "x":
        print("Jobb er ferdig")
        break
    num2_1 = float(num2)
    if action == ":" and num2_1 == 0:
        print("Kan ikke deles med null")
    elif action == "**":
        svar = num1_1 ** num2_1 
        print(num1, action, num2, "=", svar)
    elif action == "+":
        svar = num1_1 + num2_1
        print(num1, action, num2, "=", svar)
    elif action == "-":
        svar = num1_1 - num2_1
        print(num1, action, num2, "=", svar)
    elif action == ":":
        svar = num1_1 / num2_1
        print(num1, action, num2, "=", svar)
    elif action == "*":
        svar = num1_1 * num1_1
        print(num1, action, num2, "=", svar)
    elif action == "%":
        svar = num1_1 / 100 * num2_1
        print(num1, action, num2, "=", svar, "%")
    else:
        print("ukjent handling") """
