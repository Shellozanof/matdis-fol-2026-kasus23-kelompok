% =================================================================
% FILE: prolog_kb.pl
% Knowledge Base Logika Orde Pertama (FOL) Analisis Isu Kontemporer
% Tema: Tumpahan Soda Api (NaOH 48%) di Jalan Raya
%       Purwakarta-Padalarang, 24 Desember 2024
% Kelas 2C, Kasus 23, NIM 076, 091, 092
% =================================================================
%
% KB ini lanjutan dari prolog_kb.pl Modul 8 kelompok.
% 12 facts dan 5 rules Modul 8 dipertahankan apa adanya,
% lalu ditambah facts dari Modul 6, Modul 7, dan studi kasus.
%
% Aturan penamaan:
%   - predikat dan konstanta memakai huruf kecil
%   - variabel memakai huruf kapital
%
% Arti variabel:
%   X = truk          Y = lokasi        Z = zat
%   I = instansi      F = fasilitas     A, B = dua lokasi
%
% Fakta berlabel PEMBANDING adalah data rekaan untuk menguji
% logika, bukan bagian dari kejadian asli.

% -----------------------------------------------------------------
% 1. FACTS DARI MODUL 8 (12 Facts)
% discontiguous: fakta PEMBANDING sengaja ditulis terpisah di bawah
:- discontiguous muatan/2, melintas/2.
% -----------------------------------------------------------------

% truk pengangkut bahan berbahaya dan kondisinya
truk_b3(truk_d9475af).
segel_gagal(truk_d9475af).
tanpa_sensor(truk_d9475af).
tanpa_kernet(truk_d9475af).

% lokasi yang dilewati truk
melintas(truk_d9475af, cikalong_wetan).
melintas(truk_d9475af, cikamuning).

% kondisi lokasi
hujan(cikamuning).
padat_pemotor(cikalong_wetan).
padat_pemotor(cikamuning).

% daftar lokasi
lokasi(cikalong_wetan).
lokasi(cikamuning).
lokasi(padalarang).

% -----------------------------------------------------------------
% 2. FACTS TAMBAHAN (predikat dengan dua argumen)
% -----------------------------------------------------------------

% muatan truk dan sifat zatnya
muatan(truk_d9475af, soda_api).
sifat_zat(soda_api, korosif).
sifat_zat(soda_api, reaktif).

% akar masalah dari Modul 6
status_sopir(truk_d9475af, tidak_sadar_bocor).
status_pengawasan(soda_api, minim).

% dua lokasi yang dihubungkan jalan yang sama
jalur(cikalong_wetan, cikamuning).

% fasilitas kesehatan terdekat dari lokasi
faskes_terdekat(cikalong_wetan, rsud_cikalong_wetan).
faskes_terdekat(cikamuning, puskesmas_sumur_bandung).

% instansi dan tugasnya
tugas_instansi(polsek_padalarang, pengamanan_lokasi).
tugas_instansi(polres_cimahi, penyelidikan).
tugas_instansi(gegana_polda_jabar, uji_sampel).
tugas_instansi(puslabfor_polri, uji_sampel).
tugas_instansi(dlh_kbb, identifikasi_zat).

% dampak yang diberitakan
dampak(cikamuning, motor_mogok).
dampak(cikamuning, kendaraan_rusak).
dampak(cikamuning, pengendara_luka).

% PEMBANDING: truk lain dengan muatan dan lokasi yang sama,
% tetapi tidak punya masalah segel maupun sensor
muatan(truk_pembanding, soda_api).
melintas(truk_pembanding, cikamuning).

% -----------------------------------------------------------------
% 3. RULES DARI MODUL 8 (Rule 1 sampai 5)
% Variabel di kepala rule berlaku untuk semua nilai (universal).
% Variabel yang hanya ada di badan rule dibaca "ada minimal satu"
% (eksistensial).
% -----------------------------------------------------------------

% Rule 1: segel gagal dan tanpa sensor -> bocor tidak terdeteksi
bocor_tak_terdeteksi(X) :- segel_gagal(X), tanpa_sensor(X).

% Rule 2: bocor tak terdeteksi dan tanpa kernet -> tumpahan berlanjut
tumpahan_berlanjut(X) :- bocor_tak_terdeteksi(X), tanpa_kernet(X).

% Rule 3: tumpahan berlanjut dan truk melintasi Y -> Y tercemar
tercemar(Y) :- tumpahan_berlanjut(X), melintas(X, Y).

% Rule 4: Y tercemar dan hujan -> zat menyebar di Y
zat_menyebar(Y) :- tercemar(Y), hujan(Y).

% Rule 5: zat menyebar dan padat pemotor -> Y rawan korban
rawan_korban(Y) :- zat_menyebar(Y), padat_pemotor(Y).

% -----------------------------------------------------------------
% 4. RULES TAMBAHAN UNTUK EAS (Rule 6 sampai 10)
% -----------------------------------------------------------------

% Rule 6: Y tercemar zat korosif yang dibawa truk yang lewat di sana
bahaya_korosif(Y, Z) :-
    tercemar(Y),
    tumpahan_berlanjut(X),
    melintas(X, Y),
    muatan(X, Z),
    sifat_zat(Z, korosif).

% Rule 7: RANTAI 3 LANGKAH  P -> Q -> R -> S
% P bocor tak terdeteksi, Q tumpahan berlanjut,
% R lokasi tercemar, S truk wajib ganti rugi.
wajib_ganti_rugi(X, Y) :-
    bocor_tak_terdeteksi(X),
    tumpahan_berlanjut(X),
    tercemar(Y),
    melintas(X, Y).

% Rule 8: jalur terputus kalau kedua ujungnya tercemar
jalur_terputus(A, B) :-
    jalur(A, B),
    tercemar(A),
    tercemar(B).

% Rule 9: lokasi tercemar yang padat pemotor butuh penanganan medis
penanganan_medis(Y, F) :-
    tercemar(Y),
    padat_pemotor(Y),
    faskes_terdekat(Y, F).

% Rule 10: instansi dikerahkan ke lokasi yang tercemar
instansi_dikerahkan(I, Y) :-
    tercemar(Y),
    tugas_instansi(I, _).
