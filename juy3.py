with open("input3.txt", "r", encoding="utf-8") as f:
    matn = f.read()

matn = matn.title()

with open("output3.txt", "w", encoding="utf-8") as f:
    f.write(matn)
