def hitung_data(angka):
    total = sum(angka)
    rata = total / len(angka)
    maks = max(angka)
    minim = min(angka)

    genap = 0
    ganjil = 0
    for i in angka:
        if i % 2 == 0:
            genap += 1
        else:
            ganjil += 1
    
    print("\n==== Hasil Perhitungan ====")
    print("Rata-rata :", rata)
    print("Maksimum  :", maks)
    print("Minimum   :", minim)
    print("Jumlah angka :", len(angka))
    print("Angka genap  :", genap)
    print("Angka ganjil :", ganjil)
    print("----------------------------")

data = input("Masukkan daftar angka (pisahkan dengan koma): ")

try:
    angka = [float(x) for x in data.split(",")]
    hitung_data(angka)
except:
    print("Input tidak valid! pastikan pisahkan dengan koma dan hanya angka aja.")
