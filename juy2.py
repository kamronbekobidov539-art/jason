with open("matn.txt", "r", encoding="utf-8") as f:
    text = f.read().lower()

soz = input("So‘z kiriting: ").lower()

if text.find(soz) != -1:
    print("Siz kiritgan so'z faylda bor.")
else:
    print("Siz kiritgan so'z faylda yo'q.")
