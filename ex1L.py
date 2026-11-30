l=[36.8,37.1,37.5,38.2,37.9,37.4]
print(l)
print(f"le premier temperature dans la liste est : {l[0]} et le dernier temperature dans la liste est :{l[5]}")
print(f"la temperature qui enregistree à la troisieme heure est:{l[2]}")
l.append(37.4)
l[1]=37.0
l.pop(3)
print(f"le nomber de tempereture enregistree est :{len(l)}")
j=sum(l)
print(f"la moyenne de temperature est : {j/6 :.2f}")
print(f"la valeur maximale de la list est : {max(l)} et la valeur minimale dans la list est :{min(l)}")
for i in l :
    if i>=37.5 :
        print(f"les nomber superieur aux egal 37.5 est : {i}")