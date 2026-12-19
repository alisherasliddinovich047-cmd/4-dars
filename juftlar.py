n = int(input("Nechta son kiritasiz: "))
juftlar = []

for i in range(n):
    son = int(input(f"{i + 1}-sonni kiriting: "))
    if son % 2 == 0:
        juftlar.append(son)

print("Juft sonlar royxati:", juftlar)
print("Juft sonlar soni:", len(juftlar))

if juftlar:
    print("Ortacha qiymati:", sum(juftlar) / len(juftlar))
else:
    print("Juft son kiritilmadi.")
