patient = ("P001", "Ahmed", 25, 1.75, 70.5)

print("Tuple complet :", patient)
print("Identifiant :", patient[0])
print("Nom :", patient[1])
print("Age :", patient[2])
print("Taille :", patient[3], "m")
print("Poids :", patient[4], "kg")
print("Nombre d'éléments :", len(patient))
y=0
for i in patient :
    if i == "Ahmed" :
        y+=1
if y==0 :
    print("Ahmed n'est pas dans le tuple")
else:
    print("Ahmed est dans le tuple")
