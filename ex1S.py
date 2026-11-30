service_A = {"P001", "P002", "P003", "P004", "P005"}
service_B = {"P003", "P004", "P006", "P007"} 
print("Patients du service A :", service_A)
print("Patients du service B :", service_B)
print("les Patients suivis par les deux services :", service_A.union(service_B))
print("les Patients suivis uniquement par le service A:", service_A.difference(service_B))
print("les Patients suivis uniquement par le service B:", service_B.difference(service_A))
print("les Patients suivis par au moins un des services :", service_A.intersection(service_B))
k=len(service_A)+len(service_B)
print("le nombre total de patients  :", k)





