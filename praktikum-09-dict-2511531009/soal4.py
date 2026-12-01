list_kelas = input("Daftar kelas: ").split()
list_submit = input("Daftar mahasiswa yang telah submit tugas: ").split()

kelas = set(list_kelas)
submit = set(list_submit)

jml_submit = len(submit)

jml_tidak_submit = len(kelas) - jml_submit

print(f"Submitted: {jml_submit} students")
print(f"Not submitted: {jml_tidak_submit} students")

for nim in list_kelas:
    if nim not in submit:
        print(nim)