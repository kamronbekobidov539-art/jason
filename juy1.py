with open("input.txt", "r") as f:
    data = f.read().split()

natija = ""

for raqam in data:
    natija += chr(int(raqam))

with open("output.txt", "w") as f:
    f.write(natija)
