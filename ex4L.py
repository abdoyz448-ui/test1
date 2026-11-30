patient_a=[36.8,37.2,37.0,36.9]
patient_b=[37.1,38.0,37.5,37.3]
j=[]
j.extend([patient_a,patient_b])
a=sum(patient_a)/len(patient_a)
b=sum(patient_b)/len(patient_b)
print(f"la moyenne de temperature du patient A est :{a:.2f} et la moyenne de temperature du patient B est :{b:.2f}")
print(f"la temperature maximale du patient A est :{max(patient_a)} et la temperature minimale du patient A est :{min(patient_a)}")
print(f"la temperature maximale du patient B est :{max(patient_b)} et la temperature minimale du patient B est :{min(patient_b)}")
for i in j :
    for h in i :
        if h>=37.5 :
            print(f"les nomber superieur aux egal 37.5 est : {h}")
u=sorted(j)
print(f"les patients tries sont :{u}")
