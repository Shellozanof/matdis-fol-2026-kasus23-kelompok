# Template Tugas Pyswip: Pemodelan Isu Kontemporer
# Kasus 23: Tumpahan Soda Api (NaOH 48%) di Jalan Raya Purwakarta-Padalarang
from pyswip import Prolog

# Inisialisasi Prolog
prolog = Prolog()

# --- Bagian 1: Facts (10 Akar Masalah Proposisional) ---
# Nomor Fact mengikuti daftar Facts bahasa natural di Task03 (dokumen Modul 6)
print("Fakta Akar Masalah: Tumpahan Soda Api di Jalan Raya Purwakarta-Padalarang")

prolog.assertz("sopir_tanpa_kernet")            # Fact 1: Sopir tidak didampingi kernet
prolog.assertz("sopir_tidak_sadar_kebocoran")   # Fact 2: Sopir tidak sadar tangki bocor
prolog.assertz("melintas_jalan_umum")           # Fact 3: Truk melewati jalan umum, bukan jalur khusus B3
prolog.assertz("pengawasan_b3_minim")           # Fact 4: Pengawasan angkutan B3 minim
prolog.assertz("tangki_tanpa_sensor_bocor")     # Fact 5: Truk tidak punya sensor kebocoran real-time
prolog.assertz("segel_tangki_gagal")            # Fact 6: Katup dan segel tangki gagal menahan tekanan
prolog.assertz("zat_sangat_reaktif")            # Fact 7: Cairan sangat reaktif, merusak logam dan kulit
prolog.assertz("muatan_zat_korosif")            # Fact 8: Muatan berupa soda api dan zat kimia korosif lain
prolog.assertz("pemotor_padat")                 # Fact 9: Jalan dipadati pemotor
prolog.assertz("hujan_menggenang")              # Fact 10: Hujan dan genangan air melarutkan dan memercikkan cairan

# --- Bagian 2: Rules (3 Implikasi Awal) ---
print("\nRules Implikasi Awal:")

# Rule 1: Segel tangki gagal, tidak ada sensor, dan tidak ada kernet -> kebocoran tidak terdeteksi
rule1 = ("kebocoran_tidak_terdeteksi :- "
         "segel_tangki_gagal, tangki_tanpa_sensor_bocor, sopir_tanpa_kernet")
# Rule 2: Kebocoran tidak terdeteksi, truk lewat jalan umum, dan hujan -> zat menyebar di jalan umum
rule2 = ("zat_menyebar_di_jalan_umum :- "
         "kebocoran_tidak_terdeteksi, melintas_jalan_umum, hujan_menggenang")
# Rule 3: Zat menyebar di jalan umum, pemotor padat, dan zat reaktif -> banyak korban luka
rule3 = ("banyak_korban_luka :- "
         "zat_menyebar_di_jalan_umum, pemotor_padat, zat_sangat_reaktif")

for nomor, rule in enumerate([rule1, rule2, rule3], start=1):
    prolog.assertz(rule)  # tanpa titik di akhir string, pyswip menambahkannya sendiri
    print(f"Rule {nomor}: {rule}")

# --- Bagian 3: Query (3 Pertanyaan Inferensi) ---
print("\nHasil Inferensi (Query):")

queries = [
    (
        "Query 1: Apakah kebocoran tangki tidak terdeteksi?",
        "kebocoran_tidak_terdeteksi",
    ),
    (
        "Query 2: Apakah zat kimia menyebar di jalan umum?",
        "zat_menyebar_di_jalan_umum",
    ),
    (
        "Query 3: Apakah insiden menimbulkan banyak korban luka?",
        "banyak_korban_luka",
    ),
]

for pertanyaan, q in queries:
    hasil = list(prolog.query(q))
    status = bool(hasil)
    print(pertanyaan)
    print(f"  Query  : ?- {q}.")
    print(f"  Output : {hasil} -> {status}\n")
    
# Task04: diisi nanti
