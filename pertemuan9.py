import pandas as pd
import matplotlib.pyplot as plt

data = {
    "nama": ["Andi", "Budi", "Cici"],
    "umur": [21, 25, 22],
    "kota": ["Jakarta", "Bandung", "Surabaya"]
}



df = pd.DataFrame(data)

print(df)

#tambah kolom

df["nilai"] = [85, 90, 88];
print(df)

#hapus kolom

df.drop(columns=["kota"])
print(df)

df.drop(index=[1])
print(df)

#analisa statistik

datFrame = {
    "nama" : ["andi", "budi", "cici", "deni"], 
    "nilai" : [80, 75, 90, 85],
    "kelas" : ["A", "B", "A", "A"]
}

df = pd.DataFrame(datFrame)

#nilai rata rata

print(df["nilai"].mean())
print(df["nilai"].max())
print(df["nilai"].min())

#grouping

print(df.groupby("kelas")["nilai"].mean())


df["nilai"].plot(kind="bar", title="Nilai Mahasiswa")
plt.xlabel("nama")
plt.ylabel("nilai")
plt.show()
