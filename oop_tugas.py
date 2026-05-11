class Pegawai:
    def __init__(self, nip, nama, jabatan, gaji_pokok):
        self.__nip = nip  # encapsulation: private
        self.__nama = nama
        self.__jabatan = jabatan
        self.__gaji_pokok = gaji_pokok

    # Getter & Setter untuk akses data private
    def get_nip(self):
        return self.__nip
    
    def get_nama(self):
        return self.__nama
    
    def get_gaji_pokok(self):
        return self.__gaji_pokok
    
    def set_gaji_pokok(self, gaji_baru):
        if gaji_baru >= 0:
            self.__gaji_pokok = gaji_baru
        else:
            print("Gaji tidak boleh negatif")

    # Method yang akan di-override - polymorphism
    def hitung_tunjangan(self):
        return 0
    
    def hitung_gaji_total(self):
        return self.__gaji_pokok + self.hitung_tunjangan()
    
    def tampilkan_info(self):
        return (f"NIP: {self.__nip} | Nama: {self.__nama} | Jabatan: {self.__jabatan} "
                f"| Gaji Total: Rp{self.hitung_gaji_total():,.0f}")

class Guru(Pegawai):
    def __init__(self, nip, nama, gaji_pokok, mapel, jam_mengajar):
        super().__init__(nip, nama, "Guru", gaji_pokok)
        self.mapel = mapel
        self.jam_mengajar = jam_mengajar

    def hitung_tunjangan(self):
        # Tunjangan guru berdasarkan jam mengajar
        return self.jam_mengajar * 50000
    
    def tampilkan_info(self):
        base_info = super().tampilkan_info()
        return f"{base_info} | Mapel: {self.mapel} | Jam: {self.jam_mengajar} jam"

class Admin(Pegawai):
    def __init__(self, nip, nama, gaji_pokok, bagian):
        super().__init__(nip, nama, "Admin", gaji_pokok)
        self.bagian = bagian

    def hitung_tunjangan(self):
        # Tunjangan admin tetap
        return 750000
    
    def tampilkan_info(self):
        base_info = super().tampilkan_info()
        return f"{base_info} | Bagian: {self.bagian}"
        
# Buat objek pegawai
pegawai1 = Guru("12345", "Siti Aminah", 3500000, "Matematika", 24)
pegawai2 = Admin("67890", "Budi Santoso", 3000000, "Keuangan")
pegawai3 = Pegawai("11223", "Rina Dewi", "Staff Umum", 2800000)

# Simpan dalam list - polymorphism jalan di sini
daftar_pegawai = [pegawai1, pegawai2, pegawai3]

for p in daftar_pegawai:
    print(p.tampilkan_info())  # Method yang dipanggil otomatis sesuai kelasnya

