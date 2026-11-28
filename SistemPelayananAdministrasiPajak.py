from datetime import datetime

password_admin = "admin123"

jenis_pajak = ("PBB", "Kendaraan", "Usaha")

tarif_pajak = {
    "PBB": 0.005,
    "Kendaraan": 0.02,
    "Usaha": 0.01
}
denda_pajak = 0.02

wajib_pajak = {}
daftar_tagihan = []
riwayat_pembayaran = []
nik_terdaftar = set()


def input_tanggal(pesan, tahun_periode):
    while True:
        try:
            tanggal = datetime.strptime(
                input(pesan), "%d-%m-%Y"
            )

            if tanggal.year < int(tahun_periode):
                print(
                    "Tahun jatuh tempo tidak boleh lebih kecil dari "
                    "tahun periode pajak (" + str(tahun_periode) + ")!"
                )
                print("Silakan masukkan ulang tanggal jatuh tempo.")
                continue

            return tanggal.strftime("%d-%m-%Y")

        except ValueError:
            print("Tanggal tidak valid! Gunakan format DD-MM-YYYY.")
            print("Silakan masukkan ulang tanggal jatuh tempo.")


def hitung_bulan_telat(jatuh_tempo):
    sekarang = datetime.now().date()

    jatuh_tempo = datetime.strptime(
        jatuh_tempo, "%d-%m-%Y"
    ).date()

    if sekarang <= jatuh_tempo:
        return 0

    bulan = (sekarang.year - jatuh_tempo.year) * 12
    bulan += sekarang.month - jatuh_tempo.month

    if sekarang.day < jatuh_tempo.day:
        bulan -= 1

    if bulan < 1:
        bulan = 1

    return bulan


def tampilkan_tagihan(tagihan):
    print("\nNomor Tagihan:", tagihan["nomor"])
    print("NIK:", tagihan["nik"])
    print("Nama Objek:", tagihan["nama_objek"])
    print("Periode Pajak:", tagihan["periode"])
    print("Jumlah Pajak: Rp", tagihan["pajak"])
    print("Jatuh Tempo:", tagihan["jatuh_tempo"])
    print("Status:", tagihan["status"])


def menu_admin():
    password = input("Masukkan password admin: ")

    if password != password_admin:
        print("Password admin salah!")
        return

    while True:
        print("\n========== MENU ADMIN ==========")
        print("1. Tambah Nasabah")
        print("2. Lihat Data Nasabah")
        print("3. Ubah Data Nasabah")
        print("4. Hapus Nasabah")
        print("5. Tambah Objek Pajak")
        print("6. Hapus Objek Pajak")
        print("7. Terbitkan Tagihan")
        print("8. Lihat Semua Tagihan")
        print("9. Rekap Tagihan dan Pemasukan")
        print("10. Kembali")

        pilih = input("Pilih menu: ")


        if pilih == "1":
            nik = input("Masukkan NIK (16 angka): ")

            if len(nik) == 16 and nik.isdigit():
                if nik not in nik_terdaftar:
                    nama = input("Nama nasabah: ")
                    alamat = input("Alamat nasabah: ")

                    while True:
                        telepon = input("Nomor telepon (12 angka): ")

                        if len(telepon) == 12 and telepon.isdigit():
                            break
                        else:
                            print("Nomor telepon harus terdiri dari 12 angka!")

                    password = input("Buat password: ")

                    if nama != "" and alamat != "" and password != "":
                        wajib_pajak[nik] = {
                            "nama": nama,
                            "alamat": alamat,
                            "telepon": telepon,
                            "password": password,
                            "objek": []
                        }

                        nik_terdaftar.add(nik)

                        print("Nasabah berhasil ditambahkan!")
                    else:
                        print("Semua data harus diisi!")
                else:
                    print("NIK sudah terdaftar!")
            else:
                print("NIK harus terdiri dari 16 angka!")


        elif pilih == "2":
            if len(wajib_pajak) == 0:
                print("Belum ada data nasabah!")
            else:
                for nik in wajib_pajak:
                    print("\n-------------------------")
                    print("NIK:", nik)
                    print("Nama:", wajib_pajak[nik]["nama"])
                    print("Alamat:", wajib_pajak[nik]["alamat"])
                    print("Nomor Telepon:", wajib_pajak[nik]["telepon"])

                    if len(wajib_pajak[nik]["objek"]) == 0:
                        print("Belum memiliki objek pajak.")
                    else:
                        print("Daftar Objek Pajak:")

                        for objek in wajib_pajak[nik]["objek"]:
                            print("-", objek["nama"], "|", objek["jenis"])

        
        elif pilih == "3":
            nik = input("Masukkan NIK nasabah: ")

            if nik in wajib_pajak:
                print("\nData apa yang ingin diubah?")
                print("1. Password")
                print("2. Nomor Telepon")

                ubah = input("Pilih data: ")

                if ubah == "1":
                    password_baru = input("Masukkan password baru: ")

                    if password_baru != "":
                        wajib_pajak[nik]["password"] = password_baru
                        print("Password berhasil diubah!")
                    else:
                        print("Password tidak boleh kosong!")

                elif ubah == "2":
                    while True:
                        telepon_baru = input(
                            "Masukkan nomor telepon baru (12 angka): "
                        )

                        if len(telepon_baru) == 12 and telepon_baru.isdigit():
                            wajib_pajak[nik]["telepon"] = telepon_baru
                            print("Nomor telepon berhasil diubah!")
                            break
                        else:
                            print("Nomor telepon harus terdiri dari 12 angka!")

                else:
                    print("Pilihan tidak tersedia!")
            else:
                print("Nasabah tidak ditemukan!")

        
        elif pilih == "4":
            nik = input("Masukkan NIK nasabah yang ingin dihapus: ")

            if nik in wajib_pajak:
                ada_tagihan = False

                for tagihan in daftar_tagihan:
                    if tagihan["nik"] == nik:
                        ada_tagihan = True

                if ada_tagihan == False:
                    konfirmasi = input(
                        "Yakin menghapus nasabah? (ya/tidak): "
                    )

                    if konfirmasi.lower() == "ya":
                        del wajib_pajak[nik]
                        nik_terdaftar.remove(nik)

                        print("Data nasabah berhasil dihapus!")
                    else:
                        print("Penghapusan dibatalkan!")
                else:
                    print("Nasabah tidak dapat dihapus karena memiliki riwayat tagihan!")
            else:
                print("Nasabah tidak ditemukan!")

        
        elif pilih == "5":
            nik = input("Masukkan NIK nasabah: ")

            if nik in wajib_pajak:
                nama_objek = input("Nama objek pajak: ")

                print("Jenis pajak:", jenis_pajak)

                jenis_input = input("Pilih jenis pajak: ").strip().lower()

                if jenis_input == "pbb":
                    jenis = "PBB"
                elif jenis_input == "kendaraan":
                    jenis = "Kendaraan"
                elif jenis_input == "usaha":
                    jenis = "Usaha"
                else:
                    jenis = ""

                if jenis in jenis_pajak:
                    try:
                        nilai = float(input("Nilai objek pajak: "))

                        if nilai > 0:
                            objek = {
                                "nama": nama_objek,
                                "jenis": jenis,
                                "nilai": nilai
                            }

                            wajib_pajak[nik]["objek"].append(objek)

                            print("Objek pajak berhasil ditambahkan!")
                        else:
                            print("Nilai harus lebih dari 0!")

                    except ValueError:
                        print("Nilai harus berupa angka!")
                else:
                    print("Jenis pajak tidak tersedia!")
            else:
                print("Nasabah tidak ditemukan!")

        
        elif pilih == "6":
            nik = input("Masukkan NIK nasabah: ")

            if nik in wajib_pajak:
                objek_list = wajib_pajak[nik]["objek"]

                if len(objek_list) == 0:
                    print("Nasabah belum memiliki objek pajak!")
                else:
                    for i in range(len(objek_list)):
                        print(i + 1, objek_list[i]["nama"])

                    try:
                        nomor = int(input("Pilih objek yang ingin dihapus: "))

                        if nomor >= 1 and nomor <= len(objek_list):
                            objek = objek_list[nomor - 1]

                            sudah_ditagihkan = False

                            for tagihan in daftar_tagihan:
                                if tagihan["nik"] == nik and tagihan["nama_objek"] == objek["nama"]:
                                    sudah_ditagihkan = True

                            if sudah_ditagihkan == False:
                                del objek_list[nomor - 1]
                                print("Objek pajak berhasil dihapus!")
                            else:
                                print("Objek pajak tidak dapat dihapus karena sudah memiliki tagihan!")
                        else:
                            print("Nomor objek tidak tersedia!")

                    except ValueError:
                        print("Masukkan nomor berupa angka!")
            else:
                print("Nasabah tidak ditemukan!")

        
        elif pilih == "7":
            nik = input("Masukkan NIK nasabah: ")

            if nik in wajib_pajak:
                objek_list = wajib_pajak[nik]["objek"]

                if len(objek_list) == 0:
                    print("Nasabah belum memiliki objek pajak!")
                else:
                    for i in range(len(objek_list)):
                        print(i + 1, objek_list[i]["nama"])

                    try:
                        nomor_objek = int(input("Pilih objek pajak: "))

                        if nomor_objek >= 1 and nomor_objek <= len(objek_list):
                            objek = objek_list[nomor_objek - 1]

                            periode = input("Masukkan tahun periode pajak: ")

                            if not periode.isdigit() or len(periode) != 4:
                                print("Tahun periode harus terdiri dari 4 angka!")
                            else:
                                sudah_ada = False

                                for data in daftar_tagihan:
                                    if (data["nik"] == nik and
                                        data["nama_objek"] == objek["nama"] and
                                        data["periode"] == periode):
                                        sudah_ada = True

                                if sudah_ada:
                                    print("Tagihan untuk objek pajak dan periode tersebut sudah tersedia!")
                                else:
                                    pajak = objek["nilai"] * tarif_pajak[objek["jenis"]]

                                    print("\nMasukkan tanggal jatuh tempo.")
                                    print("Contoh: 01-10-2026")
                                    jatuh_tempo = input_tanggal("Tanggal jatuh tempo: ", periode)

                                    nomor = "T" + str(len(daftar_tagihan) + 1)

                                    tagihan = {
                                        "nomor": nomor,
                                        "nik": nik,
                                        "nama_objek": objek["nama"],
                                        "periode": periode,
                                        "pajak": pajak,
                                        "jatuh_tempo": jatuh_tempo,
                                        "status": "Belum Dibayar"
                                    }

                                    daftar_tagihan.append(tagihan)

                                    print("\nTagihan berhasil diterbitkan!")
                                    tampilkan_tagihan(tagihan)

                        else:
                            print("Pilihan objek tidak tersedia!")

                    except ValueError:
                        print("Masukkan nomor berupa angka!")

            else:
                print("Nasabah tidak ditemukan!")

    
        elif pilih == "8":
            if len(daftar_tagihan) == 0:
                print("Belum ada tagihan!")
            else:
                for tagihan in daftar_tagihan:
                    tampilkan_tagihan(tagihan)

        
        elif pilih == "9":
            jumlah_tagihan = len(daftar_tagihan)
            lunas = 0
            belum_lunas = 0
            total_tagihan = 0
            total_pemasukan = 0
            total_denda = 0

            
            daftar_rincian = []

            for tagihan in daftar_tagihan:
                total_tagihan += tagihan["pajak"]

                if tagihan["status"] == "Lunas":
                    lunas += 1
                    tanggal_bayar = "-"
                    pajak_dibayar = "-"

                    for pembayaran in riwayat_pembayaran:
                        if pembayaran["nomor"] == tagihan["nomor"]:
                            tanggal_bayar = pembayaran["tanggal"]
                            pajak_dibayar = pembayaran["pajak"]
                            break

                    try:
                        kunci_tanggal = datetime.strptime(
                            tanggal_bayar, "%d-%m-%Y"
                        )
                    except ValueError:
                        kunci_tanggal = datetime.max
                else:
                    belum_lunas += 1
                    tanggal_bayar = "-"
                    pajak_dibayar = "-"
                    kunci_tanggal = datetime.max

                nama_nasabah = wajib_pajak[tagihan["nik"]]["nama"]

                daftar_rincian.append((
                    kunci_tanggal,
                    tagihan["nomor"],
                    nama_nasabah,
                    tagihan["nik"],
                    tagihan["nama_objek"],
                    tagihan["jatuh_tempo"],
                    tanggal_bayar,
                    pajak_dibayar,
                    tagihan["status"]
                ))

            for pembayaran in riwayat_pembayaran:
                total_pemasukan += pembayaran["total"]
                total_denda += pembayaran["denda"]

            daftar_rincian.sort(key=lambda data: data[0])

            print("\n====== RINCIAN SETIAP TAGIHAN ======")

            if len(daftar_rincian) == 0:
                print("Belum ada data tagihan.")
            else:
                for rincian in daftar_rincian:
                    print("\n----------------------------------------")
                    print("Nomor Tagihan:", rincian[1])
                    print("Nama Nasabah:", rincian[2])
                    print("NIK:", rincian[3])
                    print("Objek:", rincian[4])
                    print("Jatuh Tempo:", rincian[5])
                    print("Tanggal Pembayaran:", rincian[6])
                    print("Jumlah Pajak Dibayarkan: Rp", rincian[7])
                    print("Status:", rincian[8])

            print("\n====== REKAPITULASI SIPAT ======")
            print("Jumlah seluruh tagihan:", jumlah_tagihan)
            print("Tagihan lunas:", lunas)
            print("Tagihan belum lunas:", belum_lunas)
            print("Total pajak diterbitkan: Rp", total_tagihan)
            print("Total denda terkumpul: Rp", total_denda)
            print("Total pemasukan: Rp", total_pemasukan)

        elif pilih == "10":
            break

        else:
            print("Pilihan tidak tersedia!")


def menu_nasabah():
    nik = input("Masukkan NIK: ")

    if nik not in wajib_pajak:
        print("Nasabah tidak ditemukan!")
        return

    password = input("Masukkan password: ")

    if password != wajib_pajak[nik]["password"]:
        print("Password salah!")
        return

    print("\nSelamat datang,", wajib_pajak[nik]["nama"])

    while True:
        print("\n========== MENU NASABAH ==========")
        print("1. Lihat Profil")
        print("2. Cek Tagihan")
        print("3. Bayar Tagihan")
        print("4. Riwayat Pembayaran")
        print("5. Kembali")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            print("\nNama:", wajib_pajak[nik]["nama"])
            print("NIK:", nik)
            print("Alamat:", wajib_pajak[nik]["alamat"])
            print("Nomor Telepon:", wajib_pajak[nik]["telepon"])


        elif pilih == "2":
            ditemukan = False

            for tagihan in daftar_tagihan:
                if tagihan["nik"] == nik:
                    ditemukan = True
                    tampilkan_tagihan(tagihan)

            if ditemukan == False:
                print("Belum ada tagihan!")

        
        elif pilih == "3":
            tagihan_saya = []

            for tagihan in daftar_tagihan:
                if tagihan["nik"] == nik and tagihan["status"] == "Belum Dibayar":
                    tagihan_saya.append(tagihan)

            if len(tagihan_saya) == 0:
                print("Tidak ada tagihan yang perlu dibayar!")
            else:
                for tagihan in tagihan_saya:
                    print(tagihan["nomor"], "-", tagihan["nama_objek"])

                nomor = input("Masukkan nomor tagihan: ").strip().upper()
                ditemukan = False

                for tagihan in tagihan_saya:
                    if tagihan["nomor"] == nomor:
                        ditemukan = True

                        bulan = hitung_bulan_telat(tagihan["jatuh_tempo"])
                        pajak = tagihan["pajak"]
                        denda = pajak * denda_pajak * bulan
                        total = pajak + denda

                        print("\n====== RINCIAN PEMBAYARAN ======")
                        print("Pajak: Rp", pajak)
                        print("Bulan keterlambatan:", bulan)
                        print("Denda: Rp", denda)
                        print("Total pembayaran: Rp", total)

                        konfirmasi = input(
                            "Bayar sekarang? (ya/tidak): "
                        ).lower()

                        if konfirmasi == "ya":
                            print("\nPilih metode pembayaran:")
                            print("1. E-Wallet")
                            print("2. M-Banking")
                            print("3. QRIS")
                            print("4. Cash")

                            metode_pilihan = input("Pilih metode pembayaran: ").strip()
                            daftar_metode = {
                                "1": "E-Wallet",
                                "2": "M-Banking",
                                "3": "QRIS",
                                "4": "Cash"
                            }

                            if metode_pilihan in daftar_metode:
                                metode = daftar_metode[metode_pilihan]
                                tanggal = datetime.now().strftime("%d-%m-%Y")

                                tagihan["status"] = "Lunas"

                                pembayaran = {
                                    "nomor": nomor,
                                    "nik": nik,
                                    "pajak": pajak,
                                    "denda": denda,
                                    "total": total,
                                    "tanggal": tanggal,
                                    "metode": metode
                                }

                                riwayat_pembayaran.append(pembayaran)

                                print("\n====== BUKTI PEMBAYARAN ======")
                                print("Nomor tagihan:", nomor)
                                print("Nama:", wajib_pajak[nik]["nama"])
                                print("Objek:", tagihan["nama_objek"])
                                print("Metode pembayaran:", metode)
                                print("Pajak: Rp", pajak)
                                print("Denda: Rp", denda)
                                print("Total: Rp", total)
                                print("Tanggal pembayaran:", tanggal)
                                print("Status: LUNAS")
                                print("Pembayaran berhasil!")
                            else:
                                print("Metode pembayaran tidak tersedia. Pembayaran dibatalkan!")

                        elif konfirmasi == "tidak":
                            print("Pembayaran dibatalkan!")
                        else:
                            print("Konfirmasi tidak valid!")

                        break

                if ditemukan == False:
                    print("Nomor tagihan tidak ditemukan!")

        
        elif pilih == "4":
            ditemukan = False

            for pembayaran in riwayat_pembayaran:
                if pembayaran["nik"] == nik:
                    ditemukan = True

                    print("\nNomor tagihan:", pembayaran["nomor"])
                    print("Pajak: Rp", pembayaran["pajak"])
                    print("Denda: Rp", pembayaran["denda"])
                    print("Total: Rp", pembayaran["total"])
                    print("Tanggal:", pembayaran["tanggal"])
                    if "metode" in pembayaran:
                        print("Metode pembayaran:", pembayaran["metode"])

            if ditemukan == False:
                print("Belum ada riwayat pembayaran!")

        elif pilih == "5":
            break

        else:
            print("Pilihan tidak tersedia!")


while True:
    print("\n===================================")
    print("              SIPAT")
    print(" SISTEM PELAYANAN ADMINISTRASI PAJAK")
    print("===================================")
    print("1. Login Admin")
    print("2. Login Nasabah")
    print("3. Keluar")

    pilih = input("Pilih menu: ")

    if pilih == "1":
        menu_admin()

    elif pilih == "2":
        menu_nasabah()

    elif pilih == "3":
        print("Terima kasih telah menggunakan SIPAT!")
        break

    else:
        print("Pilihan tidak tersedia!")