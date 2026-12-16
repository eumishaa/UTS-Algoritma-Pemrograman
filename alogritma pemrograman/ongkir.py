def hitung_ongkir(berat, anggota):
    if berat <1 or berat > 10:
        return "Data ditolak"

    if berat <= 2:
        ongkir = 10000
    else:
        ongkir = 10000 + (berat - 2) * 3000

    if anggota == "anggota":
        biaya_akhir = int(ongkir * 0.9)  # Diskon 10% untuk anggota
    else:
        biaya_akhir = ongkir

    return biaya_akhir

#Program utama
pendapatan = 0
ditolak = 0

jumlah_paket = 4

for i in range(jumlah_paket):
    berat = int(input("Masukkan berat paket (kg): "))
    anggota = input("Apakah pengirim merupakan anggota? (Ya/Tidak): ").strip().lower()

    if anggota == "ya":
        anggota_status = "anggota"
    else:
        anggota_status = "non-anggota"

    ongkir = hitung_ongkir(berat, anggota_status)

    if ongkir == "Data ditolak":
        print("Paket ditolak karena berat tidak sesuai dengan ketentuan.")
        ditolak += 1
    else:
        print(f"Ongkir untuk paket ke-{i+1}: Rp {ongkir:,}".replace(",", "."))
        pendapatan += ongkir

print(f"\nTotal pendapatan dari ongkir: Rp {pendapatan:,}".replace(",", "."))
print(f"Jumlah paket yang ditolak: {ditolak}")
print(f"Jumlah paket yang diterima: {jumlah_paket - ditolak}")