c = {"t": 37.2, "f": 78, "r": 16, "s": 98}
print(c)
print("Temperature :", c["t"])
c["f"] = 82
c["p"] = "120/80"
for k, v in c.items():
    print(k, ":", v)
s = 0
for v in c.values():
    if isinstance(v, (int, float)):
        s = s + v
m = s / 4
print("Moyenne :", m)
print("Noms :", list(c.keys()))