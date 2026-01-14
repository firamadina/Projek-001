import json
from datetime import datetime
from pathlib import Path

# File untuk menyimpan data keuangan
DATA_FILE = "keuangan_data.json"

def load_data():
    """Memuat data keuangan dari file"""
    if Path(DATA_FILE).exists():
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return {"pemasukan": [], "pengeluaran": []}

def save_data(data):
    """Menyimpan data keuangan ke file"""
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

def tambah_pemasukan(data, jumlah, deskripsi, tanggal=None):
    """Menambah pemasukan"""
    if tanggal is None:
        tanggal = datetime.now().strftime("%Y-%m-%d")
    
    data["pemasukan"].append({
        "tanggal": tanggal,
        "jumlah": jumlah,
        "deskripsi": deskripsi
    })
    save_data(data)
    print(f"✓ Pemasukan Rp{jumlah:,.0f} ({deskripsi}) berhasil ditambahkan")

def tambah_pengeluaran(data, jumlah, deskripsi, tanggal=None):
    """Menambah pengeluaran"""
    if tanggal is None:
        tanggal = datetime.now().strftime("%Y-%m-%d")
    
    data["pengeluaran"].append({
        "tanggal": tanggal,
        "jumlah": jumlah,
        "deskripsi": deskripsi
    })
    save_data(data)
    print(f"✓ Pengeluaran Rp{jumlah:,.0f} ({deskripsi}) berhasil ditambahkan")

def hitung_bulanan(data, bulan, tahun):
    """Menghitung total pemasukan dan pengeluaran untuk bulan tertentu"""
    total_pemasukan = 0
    total_pengeluaran = 0
    
    # Format bulan dan tahun untuk pencarian
    bulan_str = f"{tahun}-{bulan:02d}"
    
    # Hitung pemasukan
    for item in data["pemasukan"]:
        if item["tanggal"].startswith(bulan_str):
            total_pemasukan += item["jumlah"]
    
    # Hitung pengeluaran
    for item in data["pengeluaran"]:
        if item["tanggal"].startswith(bulan_str):
            total_pengeluaran += item["jumlah"]
    
    return total_pemasukan, total_pengeluaran

def tampilkan_ringkasan_bulanan(data, bulan, tahun):
    """Menampilkan ringkasan keuangan bulanan"""
    total_pemasukan, total_pengeluaran = hitung_bulanan(data, bulan, tahun)
    saldo = total_pemasukan - total_pengeluaran
    
    bulan_nama = ["", "Januari", "Februari", "Maret", "April", "Mei", "Juni",
                  "Juli", "Agustus", "September", "Oktober", "November", "Desember"]
    
    print("\n" + "="*50)
    print(f"RINGKASAN KEUANGAN {bulan_nama[bulan]} {tahun}".center(50))
    print("="*50)
    print(f"Total Pemasukan  : Rp{total_pemasukan:>15,.0f}")
    print(f"Total Pengeluaran: Rp{total_pengeluaran:>15,.0f}")
    print("-"*50)
    
    if saldo >= 0:
        print(f"Saldo (Surplus)  : Rp{saldo:>15,.0f} ✓")
    else:
        print(f"Saldo (Deficit)  : Rp{abs(saldo):>15,.0f} ✗")
    
    print("="*50 + "\n")

def tampilkan_detail_bulanan(data, bulan, tahun):
    """Menampilkan detail transaksi bulanan"""
    bulan_str = f"{tahun}-{bulan:02d}"
    
    bulan_nama = ["", "Januari", "Februari", "Maret", "April", "Mei", "Juni",
                  "Juli", "Agustus", "September", "Oktober", "November", "Desember"]
    
    print("\n" + "="*60)
    print(f"DETAIL TRANSAKSI {bulan_nama[bulan]} {tahun}".center(60))
    print("="*60)
    
    print("\nPEMASUKAN:")
    print("-"*60)
    total_pemasukan = 0
    ada_pemasukan = False
    
    for item in data["pemasukan"]:
        if item["tanggal"].startswith(bulan_str):
            ada_pemasukan = True
            print(f"{item['tanggal']} | {item['deskripsi']:<30} | Rp{item['jumlah']:>12,.0f}")
            total_pemasukan += item["jumlah"]
    
    if not ada_pemasukan:
        print("(Tidak ada pemasukan)")
    else:
        print("-"*60)
        print(f"{'TOTAL PEMASUKAN':<43} | Rp{total_pemasukan:>12,.0f}")
    
    print("\n\nPENGELUARAN:")
    print("-"*60)
    total_pengeluaran = 0
    ada_pengeluaran = False
    
    for item in data["pengeluaran"]:
        if item["tanggal"].startswith(bulan_str):
            ada_pengeluaran = True
            print(f"{item['tanggal']} | {item['deskripsi']:<30} | Rp{item['jumlah']:>12,.0f}")
            total_pengeluaran += item["jumlah"]
    
    if not ada_pengeluaran:
        print("(Tidak ada pengeluaran)")
    else:
        print("-"*60)
        print(f"{'TOTAL PENGELUARAN':<43} | Rp{total_pengeluaran:>12,.0f}")
    
    print("="*60 + "\n")

def menu_utama():
    """Menampilkan menu utama"""
    data = load_data()
    
    while True:
        print("\n" + "="*50)
        print("MANAJEMEN KEUANGAN BULANAN".center(50))
        print("="*50)
        print("1. Tambah Pemasukan")
        print("2. Tambah Pengeluaran")
        print("3. Lihat Ringkasan Bulanan")
        print("4. Lihat Detail Transaksi Bulanan")
        print("5. Keluar")
        print("="*50)
        
        pilihan = input("\nPilih menu (1-5): ").strip()
        
        if pilihan == "1":
            try:
                jumlah = float(input("Masukkan jumlah pemasukan (Rp): "))
                deskripsi = input("Masukkan deskripsi (misal: Gaji, Bonus): ")
                tanggal = input("Masukkan tanggal (YYYY-MM-DD) [Enter untuk hari ini]: ").strip()
                
                if not tanggal:
                    tanggal = None
                
                tambah_pemasukan(data, jumlah, deskripsi, tanggal)
                data = load_data()
            except ValueError:
                print("❌ Input tidak valid! Masukkan angka untuk jumlah.")
        
        elif pilihan == "2":
            try:
                jumlah = float(input("Masukkan jumlah pengeluaran (Rp): "))
                deskripsi = input("Masukkan deskripsi (misal: Makan, Transportasi): ")
                tanggal = input("Masukkan tanggal (YYYY-MM-DD) [Enter untuk hari ini]: ").strip()
                
                if not tanggal:
                    tanggal = None
                
                tambah_pengeluaran(data, jumlah, deskripsi, tanggal)
                data = load_data()
            except ValueError:
                print("❌ Input tidak valid! Masukkan angka untuk jumlah.")
        
        elif pilihan == "3":
            try:
                bulan = int(input("Masukkan bulan (1-12): "))
                tahun = int(input("Masukkan tahun (misal: 2024): "))
                
                if 1 <= bulan <= 12:
                    tampilkan_ringkasan_bulanan(data, bulan, tahun)
                else:
                    print("❌ Bulan harus antara 1-12!")
            except ValueError:
                print("❌ Input tidak valid! Masukkan angka untuk bulan dan tahun.")
        
        elif pilihan == "4":
            try:
                bulan = int(input("Masukkan bulan (1-12): "))
                tahun = int(input("Masukkan tahun (misal: 2024): "))
                
                if 1 <= bulan <= 12:
                    tampilkan_detail_bulanan(data, bulan, tahun)
                else:
                    print("❌ Bulan harus antara 1-12!")
            except ValueError:
                print("❌ Input tidak valid! Masukkan angka untuk bulan dan tahun.")
        
        elif pilihan == "5":
            print("\n✓ Terima kasih telah menggunakan Manajemen Keuangan!")
            break
        
        else:
            print("❌ Pilihan tidak valid! Silakan coba lagi.")

if __name__ == "__main__":
    menu_utama()
