l=[72,75,80,78,85,90,76,72]
l.append(77)
l.sort()
print(f"frequence par order croissant est :{l}")
l.sort(reverse= True)
print(f"frequence par order decroissant est :{l}")
s=0
y=0
for i in l :
    if i==80:
        s+=1
    if i == 90 :
        y+=1
if y==0 :
    print("90 n exist pas dans la list")
else:
    print("90 exist dans la list")
print(f"les nomber qui egale 80 dans la list est :{s}")
k=[]
f=0
for h in l :
    if h>=80 :
        f+=1
        k.append(h)
print(f"la list qui contient les uniquement les nomber supurieur aux egal a 80 est : {k}")
a=len(l)
s=sum(k)
d=sum(l)
print(f"le moyenne de les frequence cardiaque est :{d/a :.2f} et pour le moyenne de frequence qui superieur aux egal  a 80 est :{s/f:.2f}")