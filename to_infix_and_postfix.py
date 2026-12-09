def to_postfix(s):
    zasobnik = []
    vysledok = []
    operacie = ("+", "-", "*", "/")

    for slovo in s.split():
        if slovo == "(":
            continue
        elif slovo in operacie:
            zasobnik.append(slovo)
        elif slovo == ")":
            vysledok.append(zasobnik.pop())
        else:
            vysledok.append(slovo)

    return " ".join(vysledok)

def to_infix(s):
    zasobnik = []
    operacie = ("+", "-", "*", "/")

    for slovo in s.split():
        if slovo in operacie:
            pravy = zasobnik.pop()
            lavy = zasobnik.pop()

            vyraz = "( " + lavy + " " + slovo + " " + pravy + " )"
            zasobnik.append(vyraz)
        else:
            zasobnik.append(slovo)

    return zasobnik.pop()