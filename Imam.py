jmlh_input = 0
jmlh_genap = 0
jmlh_ganjil = 0

while True:
    masuk = input("Masukkan angka (ketik x untuk keluar bos!): ")

    if masuk.lower() == 'x':
        print("Program dihentikan bos!")
        break

    try:
        bilangan = int(masuk)
        jmlh_input += 1

        if bilangan % 2 == 0:
            jmlh_genap += 1
            jns = "genap"
        else:
            jmlh_ganjil += 1
            jns = "ganjil"

        print(f"{bilangan} adalah bilangan {jns}")

    except ValueError:
        print("Input harus berupa angka atau 'x' untuk keluar bos!")

print("\n=== HASILNYA BOSKUHHH ===")
print(f"Jumlah bilangan: {jmlh_input}")
print(f"Jumlah genap: {jmlh_genap}")
print(f"Jumlah ganjil: {jmlh_ganjil}")