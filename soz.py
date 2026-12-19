gap = input("Gap kiriting: ")
sozlar = gap.split()

print("Sozlar soni:", len(sozlar))

if sozlar:
    eng_uzun = max(sozlar, key=len)
    teskari_gap = " ".join(sozlar[::-1])
    print("Eng uzun soz:", eng_uzun)
    print("Teskari tartibda:", teskari_gap)
