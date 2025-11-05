def tambah(x, y):
    """Menambahkan dua angka"""
    return x + y

def kurang(x, y):
    """Mengurangi dua angka"""
    return x - y

def kali(x, y):
    """Mengalikan dua angka"""
    return x * y

def bagi(x, y):
    """Membagi dua angka"""
    if y == 0:
        return "Error: Pembagian dengan nol tidak dapat dilakukan"
    return x / y

def kalkulator_sederhana():
    print("Selamat datang di Kalkulator Sederhana!")
    print("Pilih operasi:")
    print("1. Tambah (+)")
    print("2. Kurang (-)")
    print("3. Kali (*)")
    print("4. Bagi (/)")

    while True:
        # Meminta input dari pengguna
        pilihan = input("Masukkan pilihan (1/2/3/4): ")

        # Memeriksa apakah pilihan valid
        if pilihan in ('1', '2', '3', '4'):
            try:
                angka1 = float(input("Masukkan angka pertama: "))
                angka2 = float(input("Masukkan angka kedua: "))
            except ValueError:
                print("Input tidak valid. Harap masukkan angka.")
                continue

            if pilihan == '1':
                print(f"{angka1} + {angka2} = {tambah(angka1, angka2)}")

            elif pilihan == '2':
                print(f"{angka1} - {angka2} = {kurang(angka1, angka2)}")

            elif pilihan == '3':
                print(f"{angka1} * {angka2} = {kali(angka1, angka2)}")

            elif pilihan == '4':
                hasil_bagi = bagi(angka1, angka2)
                if isinstance(hasil_bagi, str) and "Error" in hasil_bagi:
                    print(hasil_bagi)
                else:
                    print(f"{angka1} / {angka2} = {hasil_bagi}")
            
            # Meminta pengguna apakah ingin melanjutkan
            lanjut = input("Lakukan perhitungan lagi? (ya/tidak): ")
            if lanjut.lower() != 'ya':
                print("Terima kasih telah menggunakan kalkulator!")
                break
        else:
            print("Pilihan tidak valid. Silakan coba lagi.")

# Menjalankan fungsi kalkulator
if __name__ == "__main__":
    kalkulator_sederhana()