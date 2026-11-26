num1 = int(input("Skriv først nummer her eller 0 for å lukke programmet:"))
action = input(("Skriv hva vil du gjøre her (+, -, :, *,)"))
num2 = int(input("Skriv andre nummer her"))

"""while True:
    print("Kalkulator")
    print("Let's begin")
    if num1 == 0:
        print("Jobb er ferdig")
        break"""

if action == ":" and num2 == 0:
    print("Kan ikke deles med null")
elif action == "+":
    print(num1 + num2)
elif action == "-":
    print(num1 - num2)
elif action == ":":
    print(num1 / num2)
elif action == "*":
    print(num1 * num2)
else:
    print("ukjent handling") 