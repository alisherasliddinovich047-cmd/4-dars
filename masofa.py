x = float(input("x koordinatani kiriting: "))
y = float(input("y koordinatani kiriting: "))
nuqta = (x, y)

masofa = (nuqta[0] ** 2 + nuqta[1] ** 2) ** 0.5
print(f"Koordinata boshidan masofa: {masofa:.2f}")

px, py = nuqta
print(f"Unpacking natijasi -> x: {px}, y: {py}")
