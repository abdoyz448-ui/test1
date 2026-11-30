l = ["EQ001", "EQ002", "EQ003", "EQ002", "EQ004", "EQ001", "EQ005", "EQ003"]
s = set(l)
print("Uniques :", s)
print("Nombre uniques :", len(s))
print("Nombre liste :", len(l))
print("Doublons :")
for i in s:
    if l.count(i) > 1:
        print(i)