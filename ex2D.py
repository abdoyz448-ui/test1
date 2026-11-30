e = {"ECG001": "Fonctionnel", "IRM001": "En maintenance", "SCN001": "Fonctionnel", "ECH001": "Hors service"}
print(e)
print("IRM001 :", e["IRM001"])
e["DEF001"] = "Fonctionnel"
e["ECH001"] = "En maintenance"
del e["SCN001"]
print("Fonctionnels :")
for c, v in e.items():
    if v == "Fonctionnel":
        print(c)
print("Total :", len(e))
n = 0
for v in e.values():
    if v == "Fonctionnel":
        n = n + 1
print("Nombre fonctionnels :", n)