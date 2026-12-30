# Tugas B Modul 8: KB Kasus 23 Tumpahan Soda Api (Tahap 1 sampai 3)
from pyswip import Prolog

prolog = Prolog()

# --- 12 Facts ---
facts = [
    "truk_b3(truk_d9475af)",
    "segel_gagal(truk_d9475af)",
    "tanpa_sensor(truk_d9475af)",
    "tanpa_kernet(truk_d9475af)",
    "melintas(truk_d9475af, cikalong_wetan)",
    "melintas(truk_d9475af, cikamuning)",
    "hujan(cikamuning)",
    "padat_pemotor(cikalong_wetan)",
    "padat_pemotor(cikamuning)",
    "lokasi(cikalong_wetan)",
    "lokasi(cikamuning)",
    "lokasi(padalarang)",
]

# --- 5 Rules ---
rules = [
    "bocor_tak_terdeteksi(X) :- segel_gagal(X), tanpa_sensor(X)",
    "tumpahan_berlanjut(X) :- bocor_tak_terdeteksi(X), tanpa_kernet(X)",
    "tercemar(Y) :- tumpahan_berlanjut(X), melintas(X, Y)",
    "zat_menyebar(Y) :- tercemar(Y), hujan(Y)",
    "rawan_korban(Y) :- zat_menyebar(Y), padat_pemotor(Y)",
]

for f in facts:
    prolog.assertz(f)
for r in rules:
    prolog.assertz(r)

# --- 5 Inferensi ---
inferensi = [
    ("Inferensi 1 (Modus Ponens)", "bocor_tak_terdeteksi(X)"),
    ("Inferensi 2 (Rantai 2 langkah)", "tumpahan_berlanjut(X)"),
    ("Inferensi 3 (Rantai 3 langkah)", "tercemar(Y)"),
    ("Inferensi 4 (Gabungan, rantai 5 rule)", "rawan_korban(Y)"),
    ("Inferensi 5 (Uji negatif)", "rawan_korban(padalarang)"),
]

for nama, q in inferensi:
    hasil = list(prolog.query(q))
    if not hasil:
        print(f"{nama}: ?- {q}.  ->  False")
    elif hasil == [{}]:
        print(f"{nama}: ?- {q}.  ->  True")
    else:
        jawaban = ", ".join(f"{k} = {v}" for d in hasil for k, v in d.items())
        print(f"{nama}: ?- {q}.  ->  {jawaban}")
