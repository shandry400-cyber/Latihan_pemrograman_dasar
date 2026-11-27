#PENAMPUNGAN NAMA ORANG
list=["Wiliam", "Kate", "Anderson", "Jame", "Mady"]
for x in list:
    print(x)

print()

#PENAMBAHAN ANGGOTA
list+=["Jones",]
for x in list:
    print(x)

print()
print()
#PERUBAHAN POSISI
list[2]= "GRACE"
for x in list:
    print(x)

print()
print()
#Member
member="Thompson" in list
print(member)
print()
print()
#Pengurutan Berdasarkan Abjad
list=["Wiliam", "Kate", "Grace", "Jame", "Mady"]
list.sort()
for x in list:
    print(x)

print()
print()
#FOR
for B in list:
    print("#", B)
print()
print()
#PENGOSONGAN
list.clear()
print(list)
