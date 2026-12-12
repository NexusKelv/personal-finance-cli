from models import Transaction
from storage import load_transactions, save_transactions
from currency import convert_idr

def hitung_saldo(transactions: list) -> float:
    pemasukan = sum(t["nominal"] for t in transactions if t["jenis"] == "pemasukan")
    pengeluaran = sum(t["nominal"] for t in transactions if t["jenis"] == "pengeluaran")
    return pemasukan - pengeluaran

def main():
    while True:
        transactions = load_transactions()
        saldo = hitung_saldo(transactions)
        
        print("\n=== APLIKASI KEUANGAN PRIBADI ===")
        print(f"Saldo Saat Ini: Rp {saldo:,.0f}")
        print("1. Tambah Transaksi")
        print("2. Lihat Riwayat")
        print("3. Konversi Saldo ke USD & EUR")
        print("4. Keluar")
        
        pilihan = input("Pilih menu (1-4): ")
        
        if pilihan == "1":
            jenis = input("Jenis (pemasukan/pengeluaran): ").strip().lower()
            if jenis not in ["pemasukan", "pengeluaran"]:
                print("Jenis tidak valid!")
                continue
            kategori = input("Kategori (misal: Gaji, Makan): ").strip()
            try:
                nominal = float(input("Nominal (Rp): "))
            except ValueError:
                print("Nominal harus berupa angka!")
                continue
            catatan = input("Catatan singkat: ").strip()
            
            trx_baru = Transaction(jenis, kategori, nominal, catatan)
            transactions.append(trx_baru.to_dict())
            save_transactions(transactions)
            print("Transaksi berhasil disimpan!")
            
        elif pilihan == "2":
            print("\n--- Riwayat Transaksi ---")
            if not transactions:
                print("Belum ada transaksi.")
            for t in transactions:
                print(f"[{t['tanggal']}] {t['jenis'].upper()} - {t['kategori']}: Rp {t['nominal']:,.0f} ({t['catatan']})")
                
        elif pilihan == "3":
            print("Mengambil kurs terbaru...")
            hasil_usd = convert_idr(saldo, "USD")
            hasil_eur = convert_idr(saldo, "EUR")
            
            if hasil_usd is not None and hasil_eur is not None:
                print(f"Saldo setara dengan: ${hasil_usd:,.2f} USD")
                print(f"Saldo setara dengan: €{hasil_eur:,.2f} EUR")
            else:
                print("Gagal terhubung ke server kurs.")

                
        elif pilihan == "4":
            print("Terima kasih! Program selesai.")
            break
        else:
            print("Pilihan tidak tersedia.")

if __name__ == "__main__":
    main()
