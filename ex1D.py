p = {"i": "P001", "n": "Ahmed", "a": 25, "t": 1.75, "o": 70.5, "g": "O+"}
print(p)
print("Nom :", p["n"])
print("Age :", p["a"])
print("Groupe :", p["g"])
p["o"] = 72.0
p["s"] = "M"
del p["t"]
print("Cles :", p.keys())
print("Valeurs :", p.values())
for c, v in p.items():
    print(c, ":", v)