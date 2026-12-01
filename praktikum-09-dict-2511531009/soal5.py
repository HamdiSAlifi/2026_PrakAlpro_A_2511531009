n = int(input("Jumlah setoran: "))
setoran = {}
order = [] 

for _ in range(n):
    bagian = input("Setoran (nama nominal): ").split()
    nama = bagian[0]
    nominal = int(bagian[1])

    if nama in setoran:
        setoran[nama] += nominal
    else:
        setoran[nama] = nominal
        order.append(nama)

for nama in order:
    print(f"{nama}: {setoran[nama]}")

total_kas = sum(setoran.values())
print(f"Total cash: {total_kas}")

top_nama = ""
top_nominal = -1
for nama in order:  
    if setoran[nama] > top_nominal:
        top_nominal = setoran[nama]
        top_nama = nama

print(f"Top contributor: {top_nama} ({top_nominal})")