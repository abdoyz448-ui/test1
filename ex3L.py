j=["ECG", "IRM", "Scanner","Echographe","Moniteur multiparametre"]
for i in j :
    print(f"le nom de les equipe est :{i}")
j.append("defibrillateur")
j.pop(2)
y=0
for i in j :
    if i == "ECG" :
        y+=1
if y==0 :
    print("ECG n´exist pas dans la list")
else:
    print("ECG exist dans la list")
t=0
for i in j :
    if len(i) == 8:
        t+=1
        print(f"le nom de les equipe qui contient 8 caractere est :{t}")
print(f"le nomber de les equipe total est :{len(j)}")
l=[]
l=j.copy()
print(j,l)