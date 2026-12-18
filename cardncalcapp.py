import html
import math
import random
from datetime import datetime
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
import streamlit.components.v1 as components

# ==============================================================================
# KONFIGURASI HALAMAN & TEMA ORANYE NANOTEKNOLOGI PANGAN
# ==============================================================================
st.set_page_config(
    page_title="Card & Calc analyt!cs — Kimia Analitik · Nanoteknologi Pangan",
    page_icon="🧪",
    layout="wide",
    initial_sidebar_state="expanded",
)

THEME_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;700&family=IBM+Plex+Mono:wght@400;600&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', sans-serif;
    color: #991B1B;
}

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background-color: #FFFBF6 !important;
    color: #991B1B !important;
}

/* Header bar paling atas agar putih bersih (bukan hitam di dark mode) */
header[data-testid="stHeader"],
div[data-testid="stToolbar"],
div[data-testid="stDecoration"] {
    background-color: #FFFFFF !important;
    border-bottom: 1px solid #FECACA !important;
}

header[data-testid="stHeader"] svg,
header[data-testid="stHeader"] button,
div[data-testid="stSidebarCollapsedControl"] button,
div[data-testid="stSidebarCollapsedControl"] svg {
    color: #B91C1C !important;
    fill: #B91C1C !important;
    background-color: #FFFFFF !important;
}

/* Pastikan seluruh teks utama, paragraf, label, dan caption tidak berwarna abu-abu */
.stApp p,
.stApp li,
.stApp label,
[data-testid="stMarkdownContainer"],
[data-testid="stMarkdownContainer"] p,
[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] p,
[data-testid="stWidgetLabel"] p,
.stRadio label p,
.stSelectbox label p,
.stTextInput label p,
.stNumberInput label p,
.stTextArea label p,
.stSlider label p {
    color: #991B1B !important;
}

h1, h2, h3,
[data-testid="stHeadingWithActionElements"] h1,
[data-testid="stHeadingWithActionElements"] h2,
[data-testid="stHeadingWithActionElements"] h3 {
    font-family: 'Bricolage Grotesque', sans-serif !important;
    color: #B91C1C !important;
}

/* Kotak rumus / hasil perhitungan (st.code) berlatar putih bersih dan font merah */
div[data-testid="stCode"],
div[data-testid="stCode"] > div,
div[data-testid="stCode"] pre,
div[data-testid="stCode"] code,
div[data-testid="stCode"] span,
pre, code, .mono-val {
    font-family: 'IBM Plex Mono', monospace !important;
    background-color: #FFFFFF !important;
    color: #B91C1C !important;
}

div[data-testid="stCode"] {
    border: 1.5px solid #FECACA !important;
    border-radius: 14px !important;
    box-shadow: 0 2px 8px rgba(220, 38, 38, 0.05);
}

div[data-testid="stCode"] button {
    background-color: #FFF5F5 !important;
    color: #B91C1C !important;
}

/* Input, dropdown, dan tombol - / + angka berlatar putih + teks merah */
input, textarea,
div[data-baseweb="input"],
div[data-baseweb="input"] > div,
div[data-baseweb="base-input"],
div[data-baseweb="textarea"],
div[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    color: #991B1B !important;
    border-color: #FECACA !important;
}

div[data-testid="stNumberInput"] button,
button[data-testid="stNumberInputStepDown"],
button[data-testid="stNumberInputStepUp"],
div[data-baseweb="input"] button {
    background-color: #FFFFFF !important;
    color: #B91C1C !important;
    border-left: 1px solid #FECACA !important;
}

div[data-testid="stNumberInput"] button:hover,
button[data-testid="stNumberInputStepDown"]:hover,
button[data-testid="stNumberInputStepUp"]:hover {
    background-color: #FEF2F2 !important;
    color: #DC2626 !important;
}

div[data-testid="stNumberInput"] button svg,
div[data-baseweb="select"] svg {
    fill: #B91C1C !important;
    color: #B91C1C !important;
}

/* Menu daftar dropdown Selectbox tetap putih bersih */
div[data-baseweb="popover"],
div[data-baseweb="popover"] > div,
ul[role="listbox"],
li[role="option"] {
    background-color: #FFFFFF !important;
    color: #991B1B !important;
}

li[role="option"]:hover,
li[aria-selected="true"] {
    background-color: #FEF2F2 !important;
    color: #DC2626 !important;
}

/* Kotak notifikasi st.success / st.info / st.warning / st.error jadi putih + font merah (tidak hijau tua/hitam) */
div[data-testid="stAlert"],
div[data-testid="stAlert"] > div,
div[data-testid="stNotification"] {
    background-color: #FFFFFF !important;
    color: #991B1B !important;
    border: 1.5px solid #FECACA !important;
    border-radius: 14px !important;
}

div[data-testid="stAlert"] p,
div[data-testid="stAlert"] code,
div[data-testid="stAlert"] strong,
div[data-testid="stAlert"] span {
    color: #991B1B !important;
    background-color: transparent !important;
}

div[data-testid="stAlert"] svg {
    fill: #DC2626 !important;
    color: #DC2626 !important;
}

/* Expander & Form berlatar putih bersih */
div[data-testid="stExpander"],
div[data-testid="stExpander"] details,
div[data-testid="stExpander"] summary,
div[data-testid="stForm"] {
    background-color: #FFFFFF !important;
    color: #991B1B !important;
    border-color: #FECACA !important;
    border-radius: 14px !important;
}

div[data-testid="stExpander"] summary svg {
    fill: #B91C1C !important;
    color: #B91C1C !important;
}

/* Tabel Referensi Lab berlatar putih bersih + teks merah */
div[data-testid="stTable"],
div[data-testid="stTable"] table,
div[data-testid="stTable"] td {
    background-color: #FFFFFF !important;
    color: #991B1B !important;
    border-color: #FECACA !important;
}

div[data-testid="stTable"] th {
    background-color: #FFF5F5 !important;
    color: #B91C1C !important;
    border-color: #FECACA !important;
    font-weight: 700 !important;
}

div[data-testid="stTable"] thead th:first-child,
div[data-testid="stTable"] tbody th {
    display: none !important;
}

/* Tombol utama bernuansa merah serasi */
div.stButton > button[kind="primary"],
div[data-testid="stFormSubmitButton"] > button {
    background-color: #DC2626 !important;
    border-color: #DC2626 !important;
    color: #FFFFFF !important;
    border-radius: 12px;
    font-weight: 600;
    transition: transform 0.15s ease, background-color 0.15s ease;
}

div.stButton > button[kind="primary"] p,
div[data-testid="stFormSubmitButton"] > button p {
    color: #FFFFFF !important;
}

div.stButton > button[kind="primary"]:hover,
div[data-testid="stFormSubmitButton"] > button:hover {
    background-color: #B91C1C !important;
    border-color: #B91C1C !important;
    transform: translateY(-1px);
}

div.stButton > button[kind="secondary"] {
    border-radius: 12px;
    border-color: #FECACA !important;
    background-color: #FFFFFF !important;
    color: #991B1B !important;
}

div.stButton > button[kind="secondary"]:hover {
    border-color: #DC2626 !important;
    color: #DC2626 !important;
    background-color: #FEF2F2 !important;
}

/* Styling kartu metrik & panel */
div[data-testid="stMetric"] {
    background-color: #FFFFFF !important;
    border: 1px solid #FECACA !important;
    border-radius: 14px;
    padding: 12px 16px;
}

div[data-testid="stMetricLabel"] p {
    color: #B91C1C !important;
    font-weight: 600 !important;
}

div[data-testid="stMetricValue"] {
    font-family: 'IBM Plex Mono', monospace;
    color: #DC2626 !important;
}

/* Tab bar merah */
button[data-baseweb="tab"] p {
    color: #991B1B !important;
}

button[data-baseweb="tab"][aria-selected="true"],
button[data-baseweb="tab"][aria-selected="true"] p {
    color: #DC2626 !important;
    border-bottom-color: #DC2626 !important;
    font-weight: 700 !important;
}

/* Sidebar hangat dengan teks merah serasi */
section[data-testid="stSidebar"],
section[data-testid="stSidebar"] > div {
    background-color: #FFF5F5 !important;
    border-right: 1px solid #FECACA !important;
}

section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] span,
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: #991B1B !important;
}
</style>
"""
st.markdown(THEME_CSS, unsafe_allow_html=True)

# ==============================================================================
# DATASET KIMIA ANALITIK & NANOTEKNOLOGI PANGAN
# ==============================================================================
TOPIC_LABELS = {
    "nanopangan": "Nanoteknologi Pangan",
    "konsentrasi": "Larutan & Konsentrasi",
    "asam-basa": "Asam-Basa & Buffer",
    "titrasi": "Titrasi Volumetri",
    "gravimetri": "Gravimetri & Ksp",
}

DEFAULT_FLASHCARDS = [
    {
        "id": "fc-25",
        "topic": "nanopangan",
        "topicLabel": "Nanoteknologi Pangan",
        "difficulty": "Dasar",
        "question": "Bagaimana cara menentukan dan menghitung Efisiensi Enkapsulasi (%EE) nanopartikel kurkumin atau β-karoten pangan?",
        "hint": "Bandingkan jumlah senyawa bioaktif bebas yang tidak terenkapsulasi dengan total bioaktif awal.",
        "answer": "Setelah nanopartikel disentrifugasi atau disaring membran, supernatan yang berisi senyawa bioaktif bebas diukur konsentrasinya. Selisih antara konsentrasi total awal dan konsentrasi bebas menyatakan efisiensi enkapsulasi.",
        "formula": "%EE = [(C_total − C_bebas) / C_total] × 100%",
        "example": "Kurkumin awal 50 ppm, supernatan bebas terbaca 4,5 ppm → %EE = [(50 − 4,5) / 50] × 100% = 91,0%.",
        "labTip": "Pastikan pemisahan supernatan dilakukan sempurna agar partikel terenkapsulasi tidak ikut terhitung sebagai fraksi bebas.",
    },
    {
        "id": "fc-26",
        "topic": "nanopangan",
        "topicLabel": "Nanoteknologi Pangan",
        "difficulty": "Menengah",
        "question": "Mengapa pengukuran pH dan Potensial Zeta sangat krusial dalam menjaga kestabilan nanoemulsi atau nanoliposom pangan?",
        "hint": "Perhatikan muatan permukaan droplet saat pH mendekati titik isoelektrik emulsifier protein.",
        "answer": "Muatan permukaan nanopartikel dipengaruhi pH media. Jika pH mendekati titik isoelektrik (pI), potensial zeta mendekati 0 mV sehingga gaya tolak elektrostatik melemah dan terjadi agregasi. Nilai |ζ| > 30 mV menandakan dispersi koloid stabil.",
        "formula": "Stabilitas Elektrostatik Baik: |Potensial Zeta (ζ)| ≥ 30 mV",
        "example": "Nanoemulsi protein whey (pI ≈ 4,8) jernih pada pH 7,0 (ζ = −36 mV), namun menggumpal pada pH 4,8.",
        "labTip": "Gunakan buffer sitrat atau fosfat pangan agar pH produk tetap jauh dari titik isoelektrik pengemulsi.",
    },
    {
        "id": "fc-27",
        "topic": "nanopangan",
        "topicLabel": "Nanoteknologi Pangan",
        "difficulty": "Dasar",
        "question": "Bagaimana prinsip titrasi asam-basa untuk menentukan Total Asam Tertitrasi (TAT) pada sari jeruk atau produk fermentasi?",
        "hint": "Asam organik dominan dalam jeruk adalah asam sitrat, dititrasi menggunakan basa kuat NaOH.",
        "answer": "Total Asam Tertitrasi dihitung dari volume NaOH standar yang dibutuhkan hingga titik akhir fenolftalein (pH ~8,2), lalu dikonversi dengan massa ekivalen asam sitrat (Mr 192,12; n = 3).",
        "formula": "%TAT = [(V_NaOH × N_NaOH × BE_asam) / (m_sampel × 1000)] × 100%",
        "example": "10 mL sari jeruk memakai 14,2 mL NaOH 0,10 N (BE = 64,04) → %TAT = 0,91%.",
        "labTip": "Jika sari buah terlalu pekat oranye, encerkan dengan akuades bebas CO₂ atau gunakan pH-meter hingga pH 8,20.",
    },
    {
        "id": "fc-28",
        "topic": "nanopangan",
        "topicLabel": "Nanoteknologi Pangan",
        "difficulty": "Menengah",
        "question": "Apa hubungan pergeseran panjang gelombang serapan (λ_maks) pada sensor nanopartikel kemasan pintar atau pigmen antosianin terhadap ukuran dan pH?",
        "hint": "Nanopartikel logam mengalami resonansi plasmon permukaan (SPR), sedangkan antosianin berubah struktur terhadap pH.",
        "answer": "Pada nanopartikel emas/perak, agregasi menggeser pita SPR ke panjang gelombang lebih panjang (redshift). Pada antosianin, kenaikan pH mengubah kation flavilium (merah) menjadi basa kuinonoidal (biru-ungu).",
        "formula": "Pergeseran Merah (Redshift): Δλ_maks > 0 saat ukuran agregat meningkat",
        "example": "Film indikator nano-antosianin berubah dari merah muda (pH 3) menjadi ungu-biru (pH 8) mendeteksi amina pembusukan.",
        "labTip": "Rasio absorbansi A₅₂₀/A₆₂₀ sering dipakai untuk menguantifikasi indeks warna kemasan cerdas pangan.",
    },
    {
        "id": "fc-01",
        "topic": "konsentrasi",
        "topicLabel": "Larutan & Konsentrasi",
        "difficulty": "Dasar",
        "question": "Apa perbedaan mendasar antara Molaritas (M) dan Normalitas (N) dalam analisis volumetri?",
        "hint": "Perhatikan jumlah ion H⁺, OH⁻, atau elektron yang terlibat dalam reaksi.",
        "answer": "Molaritas menyatakan mol zat terlarut per liter larutan (mol/L), sedangkan Normalitas menyatakan mol ekivalen per liter larutan (ek/L).",
        "formula": "N = M × n   (n = ekivalen per mol reaksi)",
        "example": "H₂SO₄ 0,5 M pada netralisasi sempurna melepas 2 H⁺ (n = 2) sehingga Normalitasnya 1,0 N.",
        "labTip": "Untuk pereaksi redoks KMnO₄, nilai n bergantung pada pH media (n = 5 di asam kuat).",
    },
    {
        "id": "fc-02",
        "topic": "konsentrasi",
        "topicLabel": "Larutan & Konsentrasi",
        "difficulty": "Dasar",
        "question": "Mengapa hukum pengenceran M₁·V₁ = M₂·V₂ berlaku saat menambahkan pelarut murni ke larutan stok?",
        "hint": "Bandingkan jumlah mol zat terlarut sebelum dan sesudah pengenceran.",
        "answer": "Penambahan pelarut hanya memperbesar volume total (V₂ > V₁) dan menurunkan konsentrasi (M₂ < M₁), sedangkan jumlah mol zat terlarut tetap kekal (n₁ = n₂).",
        "formula": "M₁ × V₁ = M₂ × V₂   |   V_pelarut = V₂ − V₁",
        "example": "Membuat 250 mL HCl 0,1 M dari stok 2,0 M: V₁ = (0,1 × 250)/2,0 = 12,5 mL stok + akuades hingga 250 mL.",
        "labTip": "Saat mengencerkan asam pekat, selalu tuangkan asam perlahan ke dalam air di lemari asam.",
    },
    {
        "id": "fc-06",
        "topic": "asam-basa",
        "topicLabel": "Asam-Basa & Buffer",
        "difficulty": "Dasar",
        "question": "Bagaimana persamaan Henderson-Hasselbalch menjelaskan cara kerja larutan penyangga (buffer) asam?",
        "hint": "Lihat peran rasio konsentrasi basa konjugasi terhadap asam lemah.",
        "answer": "Persamaan Henderson-Hasselbalch menunjukkan pH buffer bergantung pada pKa asam lemah dan logaritma rasio [A⁻]/[HA]. Penambahan sedikit asam/basa hanya menggeser rasio ini secara kecil.",
        "formula": "pH = pKa + log₁₀([A⁻] / [HA])",
        "example": "Campuran 0,20 M CH₃COOH (pKa = 4,76) dan 0,20 M CH₃COONa menghasilkan pH = 4,76.",
        "labTip": "Kapasitas buffer maksimum tercapai pada pH = pKa dan efektif pada rentang pKa ± 1.",
    },
    {
        "id": "fc-10",
        "topic": "titrasi",
        "topicLabel": "Titrasi Volumetri",
        "difficulty": "Menengah",
        "question": "Mengapa Fenolftalein (pH 8,2–10,0) lebih tepat daripada Metil Jingga (pH 3,1–4,4) untuk titrasi CH₃COOH dengan NaOH?",
        "hint": "Periksa di mana letak titik ekivalen kurva titrasi asam lemah + basa kuat.",
        "answer": "Titik ekivalen titrasi asam asetat oleh NaOH berada di sekitar pH 8,7 (suasana basa akibat hidrolisis asetat). Fenolftalein berubah tepat di bagian curam kurva sekitar pH 8,2–10,0.",
        "formula": "Rentang Indikator Ideal: pH_ekivalen berada di dalam [pK_In ± 1]",
        "example": "Metil Jingga pada titrasi asam asetat berubah terlalu dini di zona buffer (~pH 4) sehingga galat ~50%.",
        "labTip": "Cukup gunakan 2–3 tetes indikator agar indikator tidak ikut mengonsumsi titran.",
    },
    {
        "id": "fc-11",
        "topic": "titrasi",
        "topicLabel": "Titrasi Volumetri",
        "difficulty": "Menengah",
        "question": "Apa arti penting titik setengah ekivalen (V = ½ V_ek) pada kurva titrasi asam lemah oleh basa kuat?",
        "hint": "Pada kondisi ini, tepat setengah asam lemah telah berubah menjadi basa konjugasinya.",
        "answer": "Saat V = ½ V_ek, konsentrasi [HA] = [A⁻]. Menurut persamaan Henderson-Hasselbalch, pH larutan pada titik tersebut tepat sama dengan pKa asam lemah.",
        "formula": "Pada V = 0,5 × V_ek:  [A⁻] = [HA]  ⇒  pH = pKa",
        "example": "Jika V_ek = 24,0 mL NaOH, maka pH saat penambahan 12,0 mL NaOH menunjukkan nilai pKa asam.",
        "labTip": "Metode setengah ekivalen dipakai untuk menentukan pKa asam organik yang belum diketahui.",
    },
    {
        "id": "fc-13",
        "topic": "gravimetri",
        "topicLabel": "Gravimetri & Ksp",
        "difficulty": "Dasar",
        "question": "Apa definisi Faktor Gravimetri (FG) dan bagaimana cara menghitung kadar analit?",
        "hint": "FG menghubungkan Mr analit dengan Mr bentuk endapan yang ditimbang.",
        "answer": "Faktor Gravimetri adalah rasio massa molar analit terhadap massa molar endapan dikalikan faktor stoikiometri (a/b).",
        "formula": "FG = (a × Mr_analit) / (b × Mr_endapan)   |   %Kadar = (m_endapan × FG / m_sampel) × 100%",
        "example": "Kadar Fe (Ar 55,85) sebagai Fe₂O₃ (Mr 159,69): FG = (2 × 55,85) / 159,69 = 0,6994.",
        "labTip": "Pilih bentuk endapan dengan FG kecil agar galat penimbangan relatif semakin kecil.",
    },
    {
        "id": "fc-29",
        "topic": "titrasi",
        "topicLabel": "Titrasi Volumetri",
        "difficulty": "Dasar",
        "question": "Bagaimana rumus dasar perhitungan Normalitas analit dan % Kadar pada analisis Titrimetri (Volumetri)?",
        "hint": "Pada titik ekivalen, jumlah ekivalen (mek) titran tepat sama dengan jumlah ekivalen (mek) analit.",
        "answer": "Prinsip utama titrimetri adalah kesetaraan ekivalen di titik ekivalen: V₁ × N₁ = V₂ × N₂. Untuk menghitung kadar analit dalam sampel padat/cair, kalikan miliekivalen titran (V × N) dengan Bobot Ekivalen (BE) analit lalu bagi massa sampel.",
        "formula": "V₁ × N₁ = V₂ × N₂   |   %Kadar = [(V_titran × N_titran × BE) / (m_sampel × 1000)] × 100%",
        "example": "25,0 mL HCl dititrasi oleh 20,0 mL NaOH 0,10 N → N_HCl = (20,0 × 0,10) / 25,0 = 0,080 N.",
        "labTip": "Lakukan pembakuan titran terlebih dahulu dengan standar primer (seperti KHP atau Na₂CO₃) sebelum menghitung kadar sampel.",
    },
]

QUIZ_QUESTIONS = [
    {
        "id": "qz-13",
        "topic": "nanopangan",
        "topicLabel": "Nanoteknologi Pangan",
        "question": "Dalam pembuatan nanokapsul kurkumin dengan konsentrasi awal 40,0 mg/L, supernatan kurkumin bebas setelah sentrifugasi memiliki kadar 3,2 mg/L. Berapakah Efisiensi Enkapsulasi (%EE)?",
        "options": ["88,0%", "90,0%", "92,0%", "96,8%"],
        "correctIndex": 2,
        "formula": "%EE = [(C_total − C_bebas) / C_total] × 100%",
        "explanation": "Kurkumin terenkapsulasi = 40,0 − 3,2 = 36,8 mg/L. Jadi %EE = (36,8 / 40,0) × 100% = 92,0%.",
    },
    {
        "id": "qz-14",
        "topic": "nanopangan",
        "topicLabel": "Nanoteknologi Pangan",
        "question": "Nanoemulsi β-karoten yang disalut protein kasein (pI = 4,6) memiliki potensial zeta −38 mV pada pH 7,0. Apa yang terjadi jika larutan diturunkan pH-nya menjadi 4,6?",
        "options": [
            "Potensial zeta melonjak ke +60 mV dan semakin stabil",
            "Muatan permukaan mendekati 0 mV sehingga droplet mudah mengalami agregasi",
            "Panjang gelombang serapan berubah ke sinar gamma",
            "Konsentrasi molar larutan naik dua kali lipat",
        ],
        "correctIndex": 1,
        "formula": "Pada pH ≈ pI: muatan bersih ≈ 0 ⇒ tolakan elektrostatik minimal",
        "explanation": "Saat pH menyamai titik isoelektrik protein penyalut (4,6), potensial zeta mendekati nol sehingga partikel mudah menggumpal.",
    },
    {
        "id": "qz-01",
        "topic": "konsentrasi",
        "topicLabel": "Larutan & Konsentrasi",
        "question": "Sebanyak 2,65 g Na₂CO₃ (Mr = 105,99 g/mol) dilarutkan dalam akuades hingga tepat 250,0 mL. Berapakah Molaritasnya?",
        "options": ["0,050 M", "0,100 M", "0,200 M", "0,250 M"],
        "correctIndex": 1,
        "formula": "M = (massa / Mr) / V(L)",
        "explanation": "Mol = 2,65 / 105,99 = 0,0250 mol. Volume = 0,250 L. Jadi M = 0,0250 / 0,250 = 0,100 M.",
    },
    {
        "id": "qz-03",
        "topic": "asam-basa",
        "topicLabel": "Asam-Basa & Buffer",
        "question": "Larutan penyangga dibuat dengan mencampurkan 0,15 M CH₃COOH (pKa = 4,76) dan 0,15 M CH₃COONa dalam volume sama. Berapakah pH buffer tersebut?",
        "options": ["3,76", "4,76", "5,76", "7,00"],
        "correctIndex": 1,
        "formula": "pH = pKa + log₁₀([A⁻] / [HA])",
        "explanation": "Karena [A⁻] = [HA], maka log₁₀(1) = 0 sehingga pH = pKa = 4,76.",
    },
    {
        "id": "qz-06",
        "topic": "titrasi",
        "topicLabel": "Titrasi Volumetri",
        "question": "Pada titrasi 25,0 mL asam format HCOOH 0,10 M (pKa = 3,75) oleh NaOH 0,10 M, berapakah pH saat volume NaOH yang ditambahkan 12,5 mL?",
        "options": ["2,38", "3,75", "7,00", "8,25"],
        "correctIndex": 1,
        "formula": "Pada V = ½ V_ek: pH = pKa",
        "explanation": "12,5 mL adalah titik setengah ekivalen (V_ek = 25,0 mL), sehingga pH = pKa = 3,75.",
    },
    {
        "id": "qz-12",
        "topic": "titrasi",
        "topicLabel": "Titrasi Volumetri",
        "question": "Sebanyak 25,0 mL larutan HCl tepat dinetralkan oleh 20,0 mL larutan standar NaOH 0,100 N. Berapakah Normalitas larutan HCl tersebut?",
        "options": ["0,050 N", "0,080 N", "0,100 N", "0,125 N"],
        "correctIndex": 1,
        "formula": "V₁ × N₁ = V₂ × N₂",
        "explanation": "N_HCl = (V_NaOH × N_NaOH) / V_HCl = (20,0 × 0,100) / 25,0 = 0,080 N.",
    },
]

REAGENT_DATA = [
    {"Senyawa": "Kalium Hidrogen Ftalat (KHP)", "Rumus": "KHC₈H₄O₄", "Mr (g/mol)": 204.22, "Valensi": 1, "Peran": "Standar Primer NaOH"},
    {"Senyawa": "Natrium Karbonat Anhidrat", "Rumus": "Na₂CO₃", "Mr (g/mol)": 105.99, "Valensi": 2, "Peran": "Standar Primer HCl/H₂SO₄"},
    {"Senyawa": "Asam Sitrat Anhidrat", "Rumus": "C₆H₈O₇", "Mr (g/mol)": 192.12, "Valensi": 3, "Peran": "Analit Asam Pangan"},
    {"Senyawa": "Natrium Hidroksida", "Rumus": "NaOH", "Mr (g/mol)": 40.00, "Valensi": 1, "Peran": "Titran Alkalimetri"},
    {"Senyawa": "Asam Klorida", "Rumus": "HCl", "Mr (g/mol)": 36.46, "Valensi": 1, "Peran": "Titran Asidimetri"},
    {"Senyawa": "Kalium Permanganat", "Rumus": "KMnO₄", "Mr (g/mol)": 158.03, "Valensi": 5, "Peran": "Titran Redoks"},
    {"Senyawa": "Dinatrium EDTA Dihidrat", "Rumus": "Na₂H₂Y·2H₂O", "Mr (g/mol)": 372.24, "Valensi": 1, "Peran": "Titran Kompleksometri"},
]

INDICATOR_DATA = [
    {"Indikator": "Metil Jingga", "Trayek pH": "3.1 – 4.4", "Warna Asam": "Merah", "Warna Basa": "Kuning-Jingga", "low": 3.1, "high": 4.4, "acid_hex": "#DC2626", "base_hex": "#F59E0B"},
    {"Indikator": "Metil Merah", "Trayek pH": "4.4 – 6.2", "Warna Asam": "Merah", "Warna Basa": "Kuning", "low": 4.4, "high": 6.2, "acid_hex": "#DC2626", "base_hex": "#EAB308"},
    {"Indikator": "Bromtimol Biru", "Trayek pH": "6.0 – 7.6", "Warna Asam": "Kuning", "Warna Basa": "Biru", "low": 6.0, "high": 7.6, "acid_hex": "#EAB308", "base_hex": "#0284C7"},
    {"Indikator": "Fenolftalein (PP)", "Trayek pH": "8.2 – 10.0", "Warna Asam": "Tak Berwarna", "Warna Basa": "Magenta", "low": 8.2, "high": 10.0, "acid_hex": "#E7E5E4", "base_hex": "#DB2777"},
]
