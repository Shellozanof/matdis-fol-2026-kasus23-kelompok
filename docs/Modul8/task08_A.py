# Tugas A Modul 8: Validitas Kebijakan Pemberantasan Hoax
from pyswip import Prolog

prolog = Prolog()

# Fakta spesifik
prolog.assertz("akun(akun1)")
prolog.assertz("menyebarkan_hoax(akun1)")

# Premis 2: Setiap akun yang menyebarkan hoax terbukti anonim
# FOL: forall x (MenyebarkanHoax(x) -> Anonim(x))
prolog.assertz("anonim(X) :- menyebarkan_hoax(X)")

# Premis 1: Setiap akun yang anonim akan sulit dilacak
# FOL: forall x (Anonim(x) -> SulitDilacak(x))
prolog.assertz("sulit_dilacak(X) :- anonim(X)")

# Premis 3: Setiap akun yang sulit dilacak akan sulit diberantas
# FOL: forall x (SulitDilacak(x) -> SulitDiberantas(x))
prolog.assertz("sulit_diberantas(X) :- sulit_dilacak(X)")

# Inferensi
hasil = list(prolog.query("sulit_diberantas(akun1)"))
print(f"?- sulit_diberantas(akun1).  ->  {bool(hasil)}")

hasil_semua = [d["X"] for d in prolog.query("sulit_diberantas(X)")]
print(f"?- sulit_diberantas(X).      ->  X = {hasil_semua}")
