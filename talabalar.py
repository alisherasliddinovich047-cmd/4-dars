talabalar = [("Ali", 85), ("Vali", 92), ("Aziza", 78)]

jami_ball = 0
eng_yuqori_ism = ""
eng_yuqori_ball = -1

for ism, ball in talabalar:
    print(f"Talaba: {ism}, Ball: {ball}")
    jami_ball += ball
    if ball > eng_yuqori_ball:
        eng_yuqori_ball = ball
        eng_yuqori_ism = ism

ortacha_ball = jami_ball / len(talabalar)

print(f"\nEng yuqori ball egasi: {eng_yuqori_ism} ({eng_yuqori_ball})")
print(f"Ortacha ball: {ortacha_ball:.2f}")
