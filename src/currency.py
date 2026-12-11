from urllib.parse import urlunparse
import requests


def convert_idr(amount: float, target_currency: str = "USD") -> float | None:
  """Mengonversi nominal IDR ke mata uang target menggunakan Frankfurter API."""
  # Menyusun URL secara aman
  scheme = "https"
  netloc = "api.frankfurter.dev"
  path = "/v1/latest"
  url = urlunparse((scheme, netloc, path, "", "", ""))

  params = {"base": "IDR", "symbols": target_currency.upper()}

  try:
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()
    rate = data.get("rates", {}).get(target_currency.upper())

    if rate:
      return round(amount * rate, 2)
    return None
  except Exception as e:
    print(f"Detail error: {e}")
    return None


# Contoh penggunaan fungsi:
if __name__ == "__main__":
  hasil = convert_idr(100000, "USD")
  print(f"Hasil konversi: {hasil} USD")
