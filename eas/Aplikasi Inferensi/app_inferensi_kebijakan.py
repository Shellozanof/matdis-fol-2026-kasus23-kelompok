# =====================================================================
# Aplikasi Streamlit: Analisis Inferensi Kebijakan
# Isu: Tumpahan Soda Api di Jalan Raya Purwakarta-Padalarang
# Kelas 2C - NIM 076, 077, 091, 092
# =====================================================================
#
# Lanjutan dari app_inferensi_streamlit.py Modul 8 kelompok.
#
# Cara menjalankan:
#   pip install -r requirements.txt
#   streamlit run app_inferensi_kebijakan.py
#
# SWI-Prolog harus sudah terpasang di komputer.
# Semua fakta dan rule ada di prolog_kb.pl, tidak ditulis di Python.
#
# Pembagian tanggung jawab (prinsip SOLID):
#   - Uji            : data satu query wajib
#   - KnowledgeBase  : memuat file .pl dan menjalankan query
#   - PemeriksaQuery : memeriksa query kustom sebelum dijalankan
#   - tampilkan_*    : urusan tampilan saja

# Pustaka bawaan Python dan dua pustaka luar (streamlit, pyswip)
import re
import threading
from dataclasses import dataclass
from pathlib import Path

import streamlit as st
from pyswip import Prolog

# Lokasi file knowledge base, satu folder dengan file ini.
# Dengan begitu aplikasi tetap jalan walau dipanggil dari folder lain.
FILE_KB = Path(__file__).with_name("prolog_kb.pl")


# frozen=True membuat data uji tidak bisa diubah saat aplikasi jalan
@dataclass(frozen=True)
class Uji:
    """Satu query wajib beserta keterangannya."""

    judul: str
    query: str
    arti: str
    alasan: str


# Delapan query wajib. Kalau mau menambah, cukup tambah di daftar ini,
# bagian tampilan tidak perlu diubah (open/closed principle).
DAFTAR_UJI = [
    Uji('Kebocoran tidak terdeteksi', 'bocor_tak_terdeteksi(X)',
        'Truk mana yang kebocorannya tidak terdeteksi?',
        'Segel gagal dan tidak ada sensor (Rule 1).'),
    Uji('Tumpahan berlanjut', 'tumpahan_berlanjut(X)',
        'Truk mana yang tumpahannya berlanjut?',
        'Kebocoran tidak terdeteksi dan tidak ada kernet (Rule 2).'),
    Uji('Lokasi tercemar', 'tercemar(Y)',
        'Lokasi mana yang tercemar?',
        'Truk yang tumpahannya berlanjut melintasi lokasi itu (Rule 3).'),
    Uji('Lokasi rawan korban', 'rawan_korban(Y)',
        'Lokasi mana yang rawan korban?',
        'Tercemar, hujan, lalu padat pemotor (Rule 3, 4, 5).'),
    Uji('Rantai 3 langkah: wajib ganti rugi', 'wajib_ganti_rugi(X, Y)',
        'Siapa yang wajib ganti rugi, dan di mana?',
        'P bocor tak terdeteksi, Q tumpahan berlanjut, R tercemar, S ganti rugi (Rule 7).'),
    Uji('Jalur terputus', 'jalur_terputus(A, B)',
        'Jalur mana yang terputus?',
        'Kedua ujung jalur tercemar (Rule 8).'),
    Uji('Penanganan medis', 'penanganan_medis(Y, F)',
        'Korban di lokasi mana dibawa ke fasilitas mana?',
        'Lokasi tercemar, padat pemotor, lalu faskes terdekat (Rule 9).'),
    Uji('Instansi dikerahkan', 'instansi_dikerahkan(I, Y)',
        'Instansi mana yang harus turun?',
        'Ada lokasi tercemar dan instansi punya tugas (Rule 10).'),
]

# Ringkasan rule untuk ditampilkan di halaman utama.
DAFTAR_RULES = [
    'bocor_tak_terdeteksi(X)',
    'tumpahan_berlanjut(X)',
    'tercemar(Y)',
    'zat_menyebar(Y)',
    'rawan_korban(Y)',
    'bahaya_korosif(Y, Z)',
    'wajib_ganti_rugi(X, Y)  (rantai 3 langkah)',
    'jalur_terputus(A, B)',
    'penanganan_medis(Y, F)',
    'instansi_dikerahkan(I, Y)',
]


# ---------------------------------------------------------------
# Lapisan logika: satu-satunya bagian yang berhubungan dengan Prolog
# ---------------------------------------------------------------
class KnowledgeBase:
    """Membungkus PySwip supaya bagian tampilan tidak bergantung padanya."""

    def __init__(self, file_kb: Path):
        self._prolog = Prolog()
        # as_posix() dipakai karena Prolog tidak suka backslash Windows
        self._prolog.consult(file_kb.as_posix())
        # Mesin Prolog hanya satu, jadi query dijalankan bergantian
        self._kunci = threading.Lock()

    def tanya(self, query: str) -> list:
        """Menjalankan query dan membuang jawaban yang kembar."""
        # maxresult membatasi jumlah jawaban agar halaman tetap ringan
        with self._kunci:
            mentah = list(self._prolog.query(query, maxresult=100))
        # Prolog bisa memberi jawaban yang sama lewat jalur berbeda,
        # jadi jawaban kembar disaring di sini
        unik = []
        for jawaban in mentah:
            baris = {nama: str(nilai) for nama, nilai in jawaban.items()}
            if baris not in unik:
                unik.append(baris)
        return unik


# ---------------------------------------------------------------
# Lapisan keamanan untuk input dari pengguna
# ---------------------------------------------------------------
class PemeriksaQuery:
    """Query kustom hanya boleh memanggil predikat milik knowledge base."""

    def __init__(self, file_kb: Path):
        isi = file_kb.read_text(encoding="utf-8")
        # Nama predikat adalah kata di awal baris yang diikuti tanda kurung
        self._boleh = set(re.findall(r"^([a-z]\w*)\(", isi, re.MULTILINE))

    def alasan_ditolak(self, query: str) -> str:
        """Mengembalikan teks kosong kalau query aman."""
        if not query:
            return "Query masih kosong."
        # Hanya huruf, angka, garis bawah, kurung, koma, dan spasi.
        # Perintah seperti shell atau halt jadi tidak bisa lolos.
        if not re.fullmatch(r"[\w\s(),]+", query):
            return "Query mengandung karakter yang tidak didukung."
        nama_dipanggil = re.findall(r"([A-Za-z_]\w*)\s*\(", query)
        if not nama_dipanggil:
            return "Tulis dalam bentuk predikat, misalnya zat_menyebar(Y)."
        # Setelah isi kurung dibuang, yang tersisa harus nama predikat saja
        sisa = re.sub(r"\([^()]*\)", "", query)
        if re.sub(r"[\s,]", "", sisa) not in ["".join(nama_dipanggil)]:
            return "Susunan query tidak dikenali."
        for nama in nama_dipanggil:
            if nama not in self._boleh:
                return f"Predikat {nama} tidak ada di knowledge base."
        return ""


@st.cache_resource
def muat_kb() -> KnowledgeBase:
    """Knowledge base cukup dimuat sekali."""
    return KnowledgeBase(FILE_KB)


# ---------------------------------------------------------------
# Lapisan tampilan
# ---------------------------------------------------------------
def tampilkan_hasil(kb: KnowledgeBase, query: str) -> None:
    """Menampilkan VALID atau TIDAK VALID beserta binding variabel."""
    try:
        hasil = kb.tanya(query)
    except Exception as galat:  # pesan galat dari Prolog
        st.error(f"Query gagal dijalankan: {galat}")
        return
    # Query ditampilkan dalam bentuk Prolog supaya mudah dicocokkan
    st.code(f"?- {query}.", language="prolog")
    if not hasil:
        st.error("TIDAK VALID: tidak ada fakta atau rule yang memenuhi.")
        return
    st.success(f"VALID ({len(hasil)} jawaban)")
    # Setiap jawaban berisi pasangan variabel dan nilainya (binding)
    for jawaban in hasil:
        if jawaban:
            st.text(", ".join(f"{k} = {v}" for k, v in jawaban.items()))


# Fungsi utama yang dipanggil Streamlit setiap kali halaman diperbarui
def tampilkan_aplikasi() -> None:
    """Menyusun halaman dari atas ke bawah."""
    st.set_page_config(page_title="Inferensi Kebijakan Tumpahan Soda Api",
                       initial_sidebar_state="collapsed")
    st.title("Analisis Inferensi Kebijakan Isu Tumpahan Soda Api")
    st.caption("Jalan Raya Purwakarta-Padalarang, 24 Desember 2024")

    # Status knowledge base
    try:
        kb = muat_kb()
    except Exception as galat:
        st.error(f"Gagal memuat prolog_kb.pl: {galat}")
        st.stop()
    st.success("prolog_kb.pl berhasil dimuat")

    with st.expander("Daftar rules"):
        for nomor, rule in enumerate(DAFTAR_RULES, start=1):
            st.text(f"{nomor}. {rule}")

    # Isi file KB tampil di samping, seperti aplikasi Modul 8
    with st.sidebar:
        st.header("Knowledge Base")
        st.code(FILE_KB.read_text(encoding="utf-8"), language="prolog")

    st.header("Uji 8 query wajib")
    for nomor, uji in enumerate(DAFTAR_UJI, start=1):
        st.subheader(f"{nomor}. {uji.judul}")
        st.write(uji.arti)
        if st.button("Uji", key=f"uji_{nomor}"):
            st.session_state[f"tampil_{nomor}"] = True
        # session_state menjaga hasil tetap tampil setelah tombol lain ditekan
        if st.session_state.get(f"tampil_{nomor}"):
            tampilkan_hasil(kb, uji.query)
            # Penjelasan singkat syarat yang membuat query bisa terbukti
            st.caption(f"Dasar inferensi: {uji.alasan}")

    # Bagian query kustom: input dibersihkan, diperiksa, lalu dijalankan
    st.header("Query kustom")
    query = st.text_input("Masukkan query",
                          placeholder="wajib_ganti_rugi(truk_pembanding, Y)")
    if st.button("Jalankan"):
        bersih = query.strip().rstrip(".")
        alasan = PemeriksaQuery(FILE_KB).alasan_ditolak(bersih)
        if alasan:
            st.warning(alasan)
        else:
            tampilkan_hasil(kb, bersih)


tampilkan_aplikasi()
