# 1-misol
son = int(input("Son kiriting: "))

if son > 0:
    print("Kvadrati:", son ** 2)
elif son < 0:
    print("Moduli:", abs(son))
else:
    print("Nol")

# 2-misol
a = int(input("1-son: "))
b = int(input("2-son: "))
c = int(input("3-son: "))

if a >= b and a >= c:
    katta = a
elif b >= a and b >= c:
    katta = b
else:
    katta = c

print("Eng katta son:", katta)

# 3-misol
yosh = int(input("Yoshingizni kiriting: "))

if 0 <= yosh <= 12:
    print("Bola")
elif 13 <= yosh <= 17:
    print("O‘smir")
elif 18 <= yosh <= 64:
    print("Kattalar")
elif yosh >= 65:
    print("Keksa")
else:
    print("Noto‘g‘ri yosh kiritildi")

# 4-misol
son = int(input("To'rt xonali son kiriting: "))

raqamlar_yigindisi = (
    son // 1000 +
    (son // 100) % 10 +
    (son // 10) % 10 +
    son % 10
)

if raqamlar_yigindisi % 2 == 0:
    print("Natija:", son * son)
else:
    print("Qoldiq:", son % 3)
