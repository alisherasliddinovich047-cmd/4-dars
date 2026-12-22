x = float(input("x koordinatani kiriting: "))
y = float(input("y koordinatani kiriting: "))

nuqta = (x, y)
masofa = (nuqta[0] ** 2 + nuqta[1] ** 2) ** 0.5

x_koord, y_koord = nuqta

print(f"Nuqta: ({x_koord}, {y_koord})")
print("Koordinata boshidan masofa:", masofa)
