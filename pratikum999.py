# Dua set penampung Keperluan Rumah Tangga
A = {"KEJU, TEPUNG, GARAM, GULA, COKELAT"}
B = {"GARAM,GULA,COKELAT, KECAP"}

print(A)
print(B)

# PENAMBAHAN KEJU
A = {"KEJU, TEPUNG, GARAM, GULA, COKELAT"}
B = {"GARAM,GULA,COKELAT, KECAP"}
B.add("KEJU")
print(A)
print(B)

# UNION
A = {"KEJU, TEPUNG, GARAM, GULA, COKELAT"}
B = {"GARAM,GULA,COKELAT, KECAP"}
C = A.union(B)
print(C)

# INTERSECTION
R = {"KEJU, TEPUNG, GARAM, GULA, COKELAT"}
S = {"GARAM,GULA,COKELAT, KECAP"}
D = R.intersection(S)
print(D)

#HAPUS GARAM
A = {"KEJU, TEPUNG, GARAM, GULA, COKELAT"}
A.discard("GARAM")
print(A)

#BARANG B TIDAK ADA DI A
A = {"KEJU, TEPUNG, GARAM, GULA, COKELAT"}
B = {"GARAM,GULA,COKELAT, KECAP"}
C = B.intersection(A)
print(C)
