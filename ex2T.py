resultat = ("ECG001", "Patient A", 78, "Normal")
i="ECG001"
l="Patient A"
g=78
h="Normal"
print("Identifiant :", i)
print("Patient :", l)
print("age :", g)
print("Résultat :", h)
l,h=h,l
print("\nAprès échange :")
print("Patient :", h)
print(" etat:", l)
nouveau_tuple=(l,g,h)
r=("01,01,1999")
f=resultat+(r,)
print("Tuple complet :", f)
