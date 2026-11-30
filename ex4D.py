p = {
    "P001": {"n": "Ahmed", "a": 25, "t": 37.1},
    "P002": {"n": "Sara", "a": 30, "t": 36.8},
    "P003": {"n": "Youssef", "a": 40, "t": 37.5}
}
print(p)
print("Nom P002 :", p["P002"]["n"])
print("Temp P003 :", p["P003"]["t"])
p["P004"] = {"n": "Salma", "a": 28, "t": 37.8}
p["P001"]["a"] = 26
s = 0
for v in p.values():
    s = s + v["t"]
m = s / len(p)
print("Moyenne temp :", m)
print("Temp > 37.0 :")
for c, v in p.items():
    if v["t"] > 37.0:
        print(c, v["n"])
print("Total patients :", len(p))