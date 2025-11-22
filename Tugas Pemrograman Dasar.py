print("::::::::::::::::::::::::::::::::::::::::")
print(":::::Selamat datang di HooperStore!:::::")   # menampilkan nama toko
print("::::::::::::::::::::::::::::::::::::::::")
nama_pelanggan = str(input("Silahkan isi nama anda: "))       # input nama pelanggan
keranjang = []                                      # untuk menyimpan semua produk yang dipilih beserta harga, jumlah, dan subtotal

print("Halo", nama_pelanggan + "! Sedang cari apa hari ini?") # menyapa pelanggan

while True:                                         # memungkinkan pelanggan menambah lebih dari satu produk sampai memilih berhenti
    print("\nKategori Produk:")                     # menampilkan kategori
    print("1. Sepatu")
    print("2. Bola Basket")
    print("3. Jersey")
    print("4. Aksesoris")

    kategori = input("Pilih kategori (1-4): ")      # memilih kategori

    if kategori == "1":
        print("\nMerek Sepatu:")                    # menampilkan merek sepatu
        print("1. Nike")
        print("2. Adidas")
        print("3. Puma")

        merek_sepatu = input("Pilih merek (1-3): ") # memilih merek

        if merek_sepatu == "1":                     # jika
            merek_sepatu = "Nike"                   # menampilkan merek
            print("\nModel Nike:")                  # \n adalah mengganti baris baru dalam teks yang ditampilkan ke layar
            print("1. Air Jordan Rp. 5.000.000")
            print("2. Kobe Rp. 4.000.000")
            print("3. Lebron Rp. 3.000.000")
            print("4. KD Rp. 2.500.000")
            print("5. Kyrie Rp. 1.500.000")
            model_sepatu = input("Pilih model (1-5): ")   # input model
            if model_sepatu not in ["1","2","3","4","5"]: # validasi input
                print("Pilihan sepatu tidak valid.")      # jika model sepatu tidak valid
                continue                                  # kembali ke awal loop
            model_sepatu = ["Air Jordan", "Kobe", "Lebron", "KD", "Kyrie"][int(model_sepatu) - 1]   # pilih model

        elif merek_sepatu == "2":
            merek_sepatu = "Adidas"
            print("\nModel Adidas:")
            print("1. Harden Rp. 2.000.000")
            print("2. DRose Rp. 1.800.000")
            print("3. Dame Rp. 1.600.000")
            model_sepatu = input("Pilih model (1-3): ")
            if model_sepatu not in ["1","2","3"]:
                print("Pilihan sepatu tidak valid.")
                continue
            model_sepatu = ["Harden", "DRose", "Dame"][int(model_sepatu) - 1]

        elif merek_sepatu == "3":
            merek_sepatu = "Puma"
            print("\nModel Puma:")
            print("1. LaMelo Rp. 2.500.000")
            print("2. Scoot Rp. 1.500.000")
            model_sepatu = input("Pilih model (1-2): ")
            if model_sepatu not in ["1","2"]:
                print("Pilihan sepatu tidak valid.")
                continue
            model_sepatu = ["LaMelo", "Scoot"][int(model_sepatu) - 1]
        else:                                                               # jika merek tidak valid
            print("Pilihan merek tidak valid.")
            continue

        nama_produk = "Sepatu " + merek_sepatu + " " + model_sepatu         # nama produk lengkap

    elif kategori == "2":
        print("\nModel Bola Basket:")
        print("1. Spalding Rp. 1.000.000")
        print("2. Wilson Rp. 1.000.000")
        print("3. Molten Rp. 500.000")
        model_bola = input("Pilih model (1-3): ")
        if model_bola not in ["1","2","3"]:
                print("Pilihan bola tidak valid.")
                continue
        model_bola = ["Spalding", "Wilson", "Molten"][int(model_bola) - 1]
        nama_produk = "Bola " + model_bola    

    elif kategori == "3":
        print("\nClub Jersey:")
        print("1. Los Angeles Lakers Rp. 1.200.000")
        print("2. Golden State Warriors Rp. 1.200.000")
        print("3. Chicago Bulls Rp. 1.200.000")
        print("4. Boston Celtics Rp. 1.200.000")
        club_jersey = input("Pilih club (1-4): ")
        if club_jersey not in ["1","2","3","4"]:
                print("Pilihan jersey tidak valid.")
                continue
        club_jersey = ["Los Angeles Lakers", "Golden State Warriors", "Chicago Bulls", "Boston Celtics"][int(club_jersey) - 1]
        nama_produk = "Jersey " + club_jersey

    elif kategori == "4":
        print("\nJenis Aksesoris:")
        print("1. Kaos Kaki Rp. 300.000")
        print("2. Topi Basket Rp. 250.000")
        print("3. Sleeve Rp. 200.000")
        jenis_aksesoris = input("Pilih jenis (1-3): ")
        if jenis_aksesoris not in ["1","2","3"]:
                print("Pilihan aksesoris tidak valid.")
                continue
        jenis_aksesoris = ["Kaos Kaki", "Topi Basket", "Sleeve"][int(jenis_aksesoris) - 1]
        nama_produk = jenis_aksesoris

    else:
        print("Pilihan tidak valid.")                       # jika kategori tidak valid
        continue

    harga = float(input("Harga " + nama_produk + ": Rp "))  # input harga produk
    jumlah = int(input("Jumlah: "))                         # input jumlah produk
    total = harga * jumlah                                  # menghitung subtotal

    keranjang.append((nama_produk, harga, jumlah, total))   # tambahkan ke keranjang

    lanjut = input("\nMau Tambah produk lain? (y/n): ").lower()     # tanya pelanggan mau belanja lagi atau tidak
    if lanjut != "y":
        break                                                       # keluar dari loop jika tidak mau tambah

print("\n=======================================")           # menampilkan struk pembelian
print("              HOOPERSTORE              ")
print("=======================================")
print("Nama Pelanggan : " + nama_pelanggan)                            # nama pelanggan
print("---------------------------------------")
print("Daftar Pembelian:")
total_belanja = 0                                            # inisialisasi total belanja
for item in keranjang:                                       # loop setiap item di keranjang
    nama_produk, harga, jumlah, subtotal = item
    print(nama_produk.ljust(30) + " " + str(jumlah) + " x Rp" + "{:,.0f}".format(harga) + " = Rp" + "{:,.0f}".format(subtotal))
    total_belanja += subtotal                                # tambahkan subtotal ke total belanja
print("Total Belanja: Rp" + "{:,.0f}".format(total_belanja)) # print total
print("---------------------------------------")
print("=======================================")
print("Terima kasih telah berbelanja di HooperStore!")
