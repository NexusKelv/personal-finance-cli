from datetime import datetime

class Transaction:
    def __init__(self, jenis: str, kategori: str, nominal: float, catatan: str = "", tanggal: str = None):
        self.tanggal = tanggal or datetime.now().strftime("%Y-%m-%d")
        self.jenis = jenis.lower()
        self.kategori = kategori
        self.nominal = nominal
        self.catatan = catatan

    def to_dict(self) -> dict:
        return {
            "tanggal": self.tanggal,
            "jenis": self.jenis,
            "kategori": self.kategori,
            "nominal": self.nominal,
            "catatan": self.catatan
        }
