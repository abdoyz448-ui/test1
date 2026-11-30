a1 = (72, 75, 78, 80)
a2 = (74,76,79,82)
print("Appareil 1 supérieur à l'appareil 2 :", a2 > a1)
a3 = a1 + a2
print("Toutes les mesures :", a3)
print("Mesures de l'appareil 1 :", a1)
print("Mesures de l'appareil 2 :", a2)
m1 = sum(a1) / len(a1)
m2 = sum(a2) / len(a2)
m3 = sum(a3) / len(a3)
print("Moyenne de l'appareil 1 :", m1)
print("Moyenne de l'appareil 2 :", m2)
print("Moyenne de toutes les mesures :", m3)
if m1 > m2 and m1 > m3:
    print("L'appareil 1 possède la moyenne la plus élevée.")
elif m2 > m1 and m2 > m3:
    print("L'appareil 2 possède la moyenne la plus élevée.")
elif m3 > m1 and m3 > m2:
    print("Toutes les mesures possèdent la moyenne la plus élevée.")
elif m1 == m2 and m3 > m1:
    print("Toutes les mesures possèdent la moyenne la plus élevée.")
elif m1 == m3 and m2 > m1:
    print("L'appareil 2 possède la moyenne la plus élevée.")
elif m2 == m3 and m1 > m2:
    print("L'appareil 1 possède la moyenne la plus élevée.")
else:
    print("Les deux appareils ont la même moyenne.")