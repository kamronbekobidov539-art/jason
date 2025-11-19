with open("sonlar.txt", "r") as f:
    data = f.read().split()

sonlar = list(map(int, data))

orta = sum(sonlar) / len(sonlar)

print(round(orta))
