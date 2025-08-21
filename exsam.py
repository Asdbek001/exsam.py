#1 "I like apples" satrida "apples" so'zini "bananas" so'ziga almashtiring va chop eting.output: I like bananas
a = ("I like apples")
print(a.replace("apples","bananas"))
#2 "Hello, world!" satrining 7 dan 12-gacha bo'lgan qismini oling va chop eting.output: world
a = "Hello,world"
print(a[7:12])
#3 input() orqali kiritilgan sonning ildiz ostini aniqlovchi dastur tuzing input: number = 25
import math
a = int(input("Sonni kiriting:"))
print(math.sqrt(a))
#4 Foydalanuvchi yoshini kiriting va uni bolalar, o'smirlar va kattalar sifatida tasniflang. 13 yoshdan kichiklar bola, 13 va 18 yosh oraliqg’idagilar o’smir va 18yoshdan kattalar katta yoshli bo’lishi kerak. input: yosh = 15
a = int(input("Yoshingizni kiriting:"))
if a > 18:
    print("Siz balog'at yoshiga yetgansiz")
elif a < 18:
    print("Siz hali o'smir yoshidasiz")
else:
    print("Siz hali tug'ilmagansiz")
#5 Foydalanuvchi kiritgan oy raqamiga qarab, o'quv yilining qaysi fasliga kirishini aniqlang. 
if a < 1 or a > 12:
    print("Noto'g'ri oy raqami kiritildi. Iltimos, 1 dan 12 gacha bo'lgan raqam kiriting.")
elif a == 1:
    print("Sizning tug'ilgan kuningiz yanvar oyida")
elif a == 2:
    print("Sizning tug'ilgan kuningiz fevral oyida")
elif a == 3:
    print("Sizning tug'ilgan kuningiz mart oyida")
elif a == 4:
    print("Sizning tug'ilgan kuningiz aprel oyida")
elif a == 5:
    print("Sizning tug'ilgan kuningiz may oyida")
elif a == 6:
    print("Sizning tug'ilgan kuningiz iyun oyida")
elif a == 7:
    print("Sizning tug'ilgan kuningiz iyul oyida")
elif a == 8:
    print("Sizning tug'ilgan kuningiz avgust oyida")
elif a == 9:
    print("Sizning tug'ilgan kuningiz sentabr oyida")
elif a == 10:
    print("Sizning tug'ilgan kuningiz oktyabr oyida")
elif a == 11:
    print("Sizning tug'ilgan kuningiz noyabr oyida")
elif a == 12:   
    print("Sizning tug'ilgan kuningiz dekabr oyida")
