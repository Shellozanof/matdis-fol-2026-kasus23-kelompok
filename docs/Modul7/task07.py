# Modul 7: Pemodelan FOL dari Akar Masalah (Kasus 23 Tumpahan Soda Api)
from pyswip import Prolog

prolog = Prolog()

# --- Tugas A.1: 5 Facts berbasis predikat n-ary (dari facts proposisional Modul 6) ---
facts_predikat = [
    "kondisi_segel(truk_d9475af, gagal)",                      # dari segel_tangki_gagal
    "pendamping(truk_d9475af, tanpa_kernet)",                  # dari sopir_tanpa_kernet
    "melintas(truk_d9475af, jalan_purwakarta_padalarang)",     # dari melintas_jalan_umum
    "kepadatan_pemotor(jalan_purwakarta_padalarang, tinggi)",  # dari pemotor_padat
    "cuaca(jalan_purwakarta_padalarang, hujan)",               # dari hujan_menggenang
]

# --- Tugas A.2: 5 Facts dengan struktur (data kuantitatif untuk graf berbobot) ---
facts_struktur = [
    "jalur(cikalong_wetan, simpang_tengah, panjang(2.55), bobot(2.55))",
    "jalur(simpang_tengah, cikamuning, panjang(5.55), bobot(5.55))",
    "jalur(cikamuning, puskesmas_sumur_bandung, panjang(0.61), bobot(0.83))",
    "muatan(truk_d9475af, zat(soda_api, kadar(48)), berat(20))",
    "dampak(jalan_purwakarta_padalarang, korban_luka(104), kendaraan_rusak(200))",
]

# --- Tugas B: 3 Rules dengan minimal dua variabel (X dan Y) ---
rules = [
    # Truk X mencemari jalan Y kalau segel X gagal dan X melintasi Y
    "mencemari(X, Y) :- kondisi_segel(X, gagal), melintas(X, Y)",
    # Jalan Y rawan korban kalau ada truk X bermuatan soda api yang mencemari Y dan Y padat pemotor
    "rawan_korban(Y) :- mencemari(X, Y), muatan(X, zat(soda_api, _), _), kepadatan_pemotor(Y, tinggi)",
    # Titik X punya akses cepat ke titik Y kalau ada jalur langsung dengan panjang kurang dari 3 km
    "akses_cepat(X, Y) :- jalur(X, Y, panjang(P), _), P < 3",
]

for f in facts_predikat + facts_struktur:
    prolog.assertz(f)
for r in rules:
    prolog.assertz(r)

print("Query 1: Truk mana mencemari jalan mana?")
for d in prolog.query("mencemari(T, J)"):
    print(f"  T = {d['T']}, J = {d['J']}")

print("\nQuery 2: Jalan mana yang rawan korban?")
print("  J =", [d["J"] for d in prolog.query("rawan_korban(J)")])

print("\nQuery 3: Pasangan titik mana yang punya akses cepat (< 3 km)?")
for d in prolog.query("akses_cepat(A, B)"):
    print(f"  {d['A']} -> {d['B']}")

print("\nQuery 4: Berapa korban luka di jalan yang tercemar?")
for d in prolog.query("mencemari(_, J), dampak(J, korban_luka(K), _)"):
    print(f"  {d['J']}: {d['K']} korban luka")
