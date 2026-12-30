% =================================================================
% FILE: prolog_kb.pl
% Knowledge Base Logika Orde Pertama (FOL) untuk Analisis Isu Kontemporer
% =================================================================

% --- TEMA: Tumpahan Soda Api (NaOH 48%) di Jalan Raya Purwakarta-Padalarang ---
% Predikat dasar : truk_b3, segel_gagal, tanpa_sensor, tanpa_kernet,
%                  melintas, hujan, padat_pemotor, lokasi
% Konstanta      : truk_d9475af, cikalong_wetan, cikamuning, padalarang

% -----------------------------------------------------------------
% 1. DEFINISI FACTS (12 Facts)
% -----------------------------------------------------------------

truk_b3(truk_d9475af).
segel_gagal(truk_d9475af).
tanpa_sensor(truk_d9475af).
tanpa_kernet(truk_d9475af).
melintas(truk_d9475af, cikalong_wetan).
melintas(truk_d9475af, cikamuning).
hujan(cikamuning).
padat_pemotor(cikalong_wetan).
padat_pemotor(cikamuning).
lokasi(cikalong_wetan).
lokasi(cikamuning).
lokasi(padalarang).

% -----------------------------------------------------------------
% 2. DEFINISI RULES (5 Rules)
% -----------------------------------------------------------------

% Rule 1: Jika segel truk X gagal dan X tanpa sensor, maka kebocoran X tidak terdeteksi.
bocor_tak_terdeteksi(X) :- segel_gagal(X), tanpa_sensor(X).

% Rule 2: Jika kebocoran X tidak terdeteksi dan X tanpa kernet, maka tumpahan X berlanjut.
tumpahan_berlanjut(X) :- bocor_tak_terdeteksi(X), tanpa_kernet(X).

% Rule 3: Jika tumpahan truk X berlanjut dan X melintasi lokasi Y, maka Y tercemar.
tercemar(Y) :- tumpahan_berlanjut(X), melintas(X, Y).

% Rule 4: Jika lokasi Y tercemar dan Y sedang hujan, maka zat menyebar di Y.
zat_menyebar(Y) :- tercemar(Y), hujan(Y).

% Rule 5: Jika zat menyebar di Y dan Y padat pemotor, maka Y rawan korban.
rawan_korban(Y) :- zat_menyebar(Y), padat_pemotor(Y).
