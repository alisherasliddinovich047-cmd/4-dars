n = int(input("Nechta son kiritasiz? "))
juftlar = []

for i in range(n):
    son = int(input(f"{i + 1}-sonni kiriting: "))
    if son % 2 == 0:
        juftlar.append(son)

print("Juft sonlar ro'yxati:", juftlar)
print("Juft sonlar soni:", len(juftlar))

if len(juftlar) > 0:
    ortacha = sum(juftlar) / len(juftlar)
    print("O'rtacha qiymat:", ortacha)
else:
    print("Juft sonlar kiritilmadi.")
