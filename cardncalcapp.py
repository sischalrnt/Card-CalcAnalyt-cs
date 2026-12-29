[theme]
base = "light"
primaryColor = "#DC2626"
backgroundColor = "#FFFBF6"
secondaryBackgroundColor = "#FFF5F5"
textColor = "#000000"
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
    color: #000000;
}

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background-color: #FFFBF6 !important;
    color: #000000 !important;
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
    color: #000000 !important;
    fill: #000000 !important;
    background-color: #FFFFFF !important;
}

/* Pastikan seluruh teks utama, paragraf, label, dan caption berwarna hitam */
.stApp p,
.stApp li,
.stApp label,
.stApp strong,
.stApp em,
.stApp small,
.stApp a,
[data-testid="stMarkdownContainer"],
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] span,
[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] p,
[data-testid="stWidgetLabel"] p,
[data-testid="stSlider"] div,
.stRadio label p,
.stSelectbox label p,
.stTextInput label p,
.stNumberInput label p,
.stTextArea label p,
.stSlider label p {
    color: #000000 !important;
}

h1, h2, h3, h4,
[data-testid="stHeadingWithActionElements"] h1,
[data-testid="stHeadingWithActionElements"] h2,
[data-testid="stHeadingWithActionElements"] h3 {
    font-family: 'Bricolage Grotesque', sans-serif !important;
    color: #000000 !important;
}

/* Kotak rumus / hasil perhitungan (st.code) berlatar putih bersih dan font hitam */
div[data-testid="stCode"],
div[data-testid="stCode"] > div,
div[data-testid="stCode"] pre,
div[data-testid="stCode"] code,
div[data-testid="stCode"] span,
pre, code, .mono-val {
    font-family: 'IBM Plex Mono', monospace !important;
    background-color: #FFFFFF !important;
    color: #000000 !important;
}

div[data-testid="stCode"] {
    border: 1.5px solid #FECACA !important;
    border-radius: 14px !important;
    box-shadow: 0 2px 8px rgba(220, 38, 38, 0.05);
}

div[data-testid="stCode"] button {
    background-color: #FFF5F5 !important;
    color: #000000 !important;
}

/* Input, dropdown, dan tombol - / + angka berlatar putih + teks hitam */
input, textarea,
div[data-baseweb="input"],
div[data-baseweb="input"] > div,
div[data-baseweb="base-input"],
div[data-baseweb="textarea"],
div[data-baseweb="select"] > div,
div[data-baseweb="select"] span {
    background-color: #FFFFFF !important;
    color: #000000 !important;
    border-color: #FECACA !important;
}

div[data-testid="stNumberInput"] button,
button[data-testid="stNumberInputStepDown"],
button[data-testid="stNumberInputStepUp"],
div[data-baseweb="input"] button {
    background-color: #FFFFFF !important;
    color: #000000 !important;
    border-left: 1px solid #FECACA !important;
}

div[data-testid="stNumberInput"] button:hover,
button[data-testid="stNumberInputStepDown"]:hover,
button[data-testid="stNumberInputStepUp"]:hover {
    background-color: #FEF2F2 !important;
    color: #000000 !important;
}

div[data-testid="stNumberInput"] button svg,
div[data-baseweb="select"] svg {
    fill: #000000 !important;
    color: #000000 !important;
}

/* Menu daftar dropdown Selectbox tetap putih bersih */
div[data-baseweb="popover"],
div[data-baseweb="popover"] > div,
ul[role="listbox"],
li[role="option"] {
    background-color: #FFFFFF !important;
    color: #000000 !important;
}

li[role="option"]:hover,
li[aria-selected="true"] {
    background-color: #FEF2F2 !important;
    color: #000000 !important;
}

/* Kotak notifikasi st.success / st.info / st.warning / st.error jadi putih + font hitam */
div[data-testid="stAlert"],
div[data-testid="stAlert"] > div,
div[data-testid="stNotification"] {
    background-color: #FFFFFF !important;
    color: #000000 !important;
    border: 1.5px solid #FECACA !important;
    border-radius: 14px !important;
}

div[data-testid="stAlert"] p,
div[data-testid="stAlert"] code,
div[data-testid="stAlert"] strong,
div[data-testid="stAlert"] span {
    color: #000000 !important;
    background-color: transparent !important;
}

div[data-testid="stAlert"] svg {
    fill: #000000 !important;
    color: #000000 !important;
}

/* Expander & Form berlatar putih bersih */
div[data-testid="stExpander"],
div[data-testid="stExpander"] details,
div[data-testid="stExpander"] summary,
div[data-testid="stExpander"] summary p,
div[data-testid="stForm"] {
    background-color: #FFFFFF !important;
    color: #000000 !important;
    border-color: #FECACA !important;
    border-radius: 14px !important;
}

div[data-testid="stExpander"] summary svg {
    fill: #000000 !important;
    color: #000000 !important;
}

/* Tabel Referensi Lab berlatar putih bersih + teks hitam */
div[data-testid="stTable"],
div[data-testid="stTable"] table,
div[data-testid="stTable"] td {
    background-color: #FFFFFF !important;
    color: #000000 !important;
    border-color: #FECACA !important;
}

div[data-testid="stTable"] th {
    background-color: #FFF5F5 !important;
    color: #000000 !important;
    border-color: #FECACA !important;
    font-weight: 700 !important;
}

div[data-testid="stTable"] thead th:first-child,
div[data-testid="stTable"] tbody th {
    display: none !important;
}

/* Tombol utama bernuansa merah serasi (teks putih agar tetap terbaca) */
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
div.stButton > button[kind="primary"] span,
div[data-testid="stFormSubmitButton"] > button p,
div[data-testid="stFormSubmitButton"] > button span {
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
    color: #000000 !important;
}

div.stButton > button[kind="secondary"] p,
div.stButton > button[kind="secondary"] span {
    color: #000000 !important;
}

div.stButton > button[kind="secondary"]:hover {
    border-color: #DC2626 !important;
    color: #000000 !important;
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
    color: #000000 !important;
    font-weight: 600 !important;
}

div[data-testid="stMetricValue"],
div[data-testid="stMetricValue"] div {
    font-family: 'IBM Plex Mono', monospace;
    color: #000000 !important;
}

/* Tab bar dengan font hitam & garis aktif merah */
button[data-baseweb="tab"] p {
    color: #000000 !important;
}

button[data-baseweb="tab"][aria-selected="true"],
button[data-baseweb="tab"][aria-selected="true"] p {
    color: #000000 !important;
    border-bottom-color: #DC2626 !important;
    font-weight: 700 !important;
}

/* Sidebar hangat dengan teks hitam */
section[data-testid="stSidebar"],
section[data-testid="stSidebar"] > div {
    background-color: #FFF5F5 !important;
    border-right: 1px solid #FECACA !important;
}

section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] span,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: #000000 !important;
}

/* Pop-up Dialog & Toast berlatar putih bersih + teks hitam */
div[data-testid="stDialog"] div[role="dialog"],
div[data-testid="stDialog"] div[role="dialog"] > div,
div[role="dialog"] {
    background-color: #FFFFFF !important;
    color: #000000 !important;
    border: 2px solid #FECACA !important;
    border-radius: 18px !important;
}

div[data-testid="stDialog"] p,
div[data-testid="stDialog"] span,
div[data-testid="stDialog"] h1,
div[data-testid="stDialog"] h2,
div[data-testid="stDialog"] h3,
div[data-testid="stDialog"] li,
div[data-testid="stDialog"] strong,
div[data-testid="stDialog"] code {
    color: #000000 !important;
}

div[data-testid="stDialog"] button[kind="primary"] p,
div[data-testid="stDialog"] button[kind="primary"] span {
    color: #FFFFFF !important;
}

div[data-testid="stDialog"] button[aria-label="Close"] svg {
    fill: #000000 !important;
    color: #000000 !important;
}

div[data-testid="stToast"],
div[data-testid="stToast"] > div {
    background-color: #FFFFFF !important;
    color: #000000 !important;
    border: 1.5px solid #FCA5A5 !important;
    border-radius: 14px !important;
    box-shadow: 0 6px 20px rgba(0, 0, 0, 0.12) !important;
}

div[data-testid="stToast"] p {
    color: #000000 !important;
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


# ==============================================================================
# INISIALISASI SESSION STATE
# ==============================================================================
if "custom_cards" not in st.session_state:
    st.session_state.custom_cards = []
if "mastery" not in st.session_state:
    st.session_state.mastery = {}
if "card_idx" not in st.session_state:
    st.session_state.card_idx = 0
if "calc_history" not in st.session_state:
    st.session_state.calc_history = []
if "quiz_idx" not in st.session_state:
    st.session_state.quiz_idx = 0
if "quiz_score" not in st.session_state:
    st.session_state.quiz_score = 0
if "quiz_answered" not in st.session_state:
    st.session_state.quiz_answered = None
if "celebration" not in st.session_state:
    st.session_state.celebration = None
if "active_popup" not in st.session_state:
    st.session_state.active_popup = "welcome"
if "pending_toast" not in st.session_state:
    st.session_state.pending_toast = None
if "quiz_popup_shown" not in st.session_state:
    st.session_state.quiz_popup_shown = False
    # ==============================================================================
# FUNGSI PERHITUNGAN KIMIA ANALITIK
# ==============================================================================
def calc_titration_ph(mode: str, ca: float, va: float, cb: float, vb: float, pka: float) -> float:
    kw = 1e-14
    vt = va + vb
    if vt <= 0:
        return 7.0
    c_a = (ca * va) / vt
    c_t = (cb * vb) / vt
    k_w = 10 ** (-pka)

    def balance(ph: float) -> float:
        h = 10 ** (-ph)
        oh = kw / h
        if mode == "Asam Kuat + Basa Kuat":
            return c_t + h - c_a - oh
        elif mode == "Asam Lemah + Basa Kuat":
            a_minus = (c_a * k_w) / (k_w + h)
            return c_t + h - a_minus - oh
        else:
            bh_plus = (c_a * k_w) / (k_w + oh)
            return bh_plus + h - c_t - oh

    low, high = 0.0, 14.0
    for _ in range(55):
        mid = (low + high) / 2.0
        if balance(mid) > 0:
            low = mid
        else:
            high = mid
    return (low + high) / 2.0


def render_celebration_banner(title_txt: str, subtitle_txt: str):
    """Animasi selebrasi Si NanoLabu saat flashcard dikuasai atau kuis selesai."""
    t_esc = html.escape(title_txt)
    s_esc = html.escape(subtitle_txt)
    html_code = f"""
    <div style="display:flex;align-items:center;gap:16px;background:linear-gradient(135deg,#FFF5F5 0%,#FFF7ED 100%);border:2px solid #FCA5A5;border-radius:18px;padding:14px 18px;font-family:'Plus Jakarta Sans',sans-serif;box-sizing:border-box;animation:popIn 0.45s cubic-bezier(0.34,1.56,0.64,1);">
      <style>
        @keyframes popIn {{ 0%{{opacity:0;transform:scale(0.92) translateY(8px)}} 100%{{opacity:1;transform:scale(1) translateY(0)}} }}
        @keyframes labJump {{ 0%,100%{{transform:translateY(0) rotate(-4deg)}} 50%{{transform:translateY(-8px) rotate(4deg)}} }}
        @keyframes blink {{ 0%,90%,100%{{transform:scaleY(1)}} 95%{{transform:scaleY(0.1)}} }}
        @keyframes wave {{ 0%,100%{{transform:translateX(-4px)}} 50%{{transform:translateX(4px)}} }}
        @keyframes bubble {{ 0%{{transform:translateY(10px) scale(0.6);opacity:0}} 40%{{opacity:1}} 100%{{transform:translateY(-22px) scale(1.15);opacity:0}} }}
        .flask-party {{ animation: labJump 1.4s ease-in-out infinite; flex-shrink:0; }}
        .eyes {{ transform-box:fill-box; transform-origin:center; animation: blink 3.2s ease-in-out infinite; }}
        .liq {{ animation: wave 1.6s ease-in-out infinite; }}
        .b1 {{ animation: bubble 1.5s ease-in infinite; }}
        .b2 {{ animation: bubble 2.0s ease-in 0.5s infinite; }}
      </style>
      <div class="flask-party">
        <svg width="66" height="66" viewBox="0 0 88 88">
          <defs><clipPath id="fc2"><path d="M35 16 L53 16 L53 31 L69 60 C71 65 67 71 61 71 L27 71 C21 71 17 65 19 60 L35 31 Z"/></clipPath></defs>
          <circle cx="38" cy="24" r="2.6" fill="#DC2626" class="b1"/>
          <circle cx="50" cy="21" r="2.2" fill="#F97316" class="b2"/>
          <g clip-path="url(#fc2)">
            <g class="liq">
              <rect x="8" y="42" width="72" height="36" fill="#EF4444"/>
              <path d="M8 42 Q 26 36, 44 42 T 80 42 L80 49 L8 49 Z" fill="#F97316"/>
            </g>
          </g>
          <path d="M35 16 L53 16 L53 31 L69 60 C71 65 67 71 61 71 L27 71 C21 71 17 65 19 60 L35 31 Z" fill="none" stroke="#B91C1C" stroke-width="2.8"/>
          <rect x="32" y="12" width="24" height="5" rx="2.5" fill="#B91C1C"/>
          <g class="eyes">
            <circle cx="37" cy="52" r="2.4" fill="#1C1917"/>
            <circle cx="51" cy="52" r="2.4" fill="#1C1917"/>
          </g>
          <path d="M39.5 55 Q 44 61, 48.5 55" fill="none" stroke="#1C1917" stroke-width="2.2" stroke-linecap="round"/>
        </svg>
      </div>
      <div style="flex:1;min-width:0;">
        <div style="font-size:15px;font-weight:700;color:#000000;margin-bottom:3px;">{t_esc}</div>
        <div style="font-size:13px;color:#000000;line-height:1.45;">{s_esc}</div>
      </div>
    </div>
    """
    components.html(html_code, height=118)


def render_flip_card(card: dict):
    """Render kartu Flashcard 3D flip mulus di dalam Streamlit."""
    q = html.escape(card["question"])
    h = html.escape(card["hint"])
    a = html.escape(card["answer"])
    f = html.escape(card["formula"])
    ex = html.escape(card["example"])
    tip = html.escape(card["labTip"])
    topic = html.escape(card["topicLabel"])
    diff = html.escape(card["difficulty"])

    html_code = f"""
    <style>
      @import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;700&family=IBM+Plex+Mono:wght@400;600&family=Plus+Jakarta+Sans:wght@400;500;600&display=swap');
      body {{ margin:0; font-family:'Plus Jakarta Sans',sans-serif; background:transparent; }}
      .scene {{ perspective:1400px; width:100%; }}
      .card {{
        display:grid; grid-template-columns:1fr;
        transform-style:preserve-3d;
        transition: transform 0.55s cubic-bezier(0.34, 1.56, 0.64, 1);
        cursor:pointer;
      }}
      .card.flipped {{ transform: rotateY(180deg); }}
      .face {{
        grid-column:1; grid-row:1;
        backface-visibility:hidden; -webkit-backface-visibility:hidden;
        background:#FFFFFF; border:1.5px solid #FECACA; border-radius:18px;
        padding:22px; min-height:340px; box-sizing:border-box;
        display:flex; flex-direction:column; justify-content:space-between;
        box-shadow: 0 2px 10px rgba(220,38,38,0.06);
      }}
      .front {{ transform: rotateY(0deg) translateZ(1px); }}
      .back {{ transform: rotateY(180deg) translateZ(1px); border-color:#EF4444; border-width:2px; }}
      .meta {{ font-size:12px; color:#000000; }}
      .meta span {{ color:#000000; font-weight:700; }}
      .q-text {{ font-family:'Bricolage Grotesque',sans-serif; font-size:21px; font-weight:700; color:#000000; line-height:1.35; margin:16px 0; }}
      .ans-text {{ font-size:14px; color:#000000; line-height:1.5; margin-top:8px; }}
      .hint-box {{ display:none; background:#FEF2F2; border:1px solid #FECACA; padding:10px 12px; border-radius:10px; font-size:13px; color:#000000; margin-top:8px; }}
      .btn-hint {{ background:#FEF2F2; border:none; padding:7px 12px; border-radius:10px; font-size:12px; font-weight:600; color:#000000; cursor:pointer; }}
      .formula-box {{ background:#FFF5F5; border:1px solid #FECACA; border-radius:12px; padding:10px 14px; margin:10px 0; }}
      .formula-val {{ font-family:'IBM Plex Mono',monospace; font-size:13px; color:#000000; font-weight:600; }}
      .grid2 {{ display:grid; grid-template-columns:1fr 1fr; gap:10px; margin-top:8px; }}
      .mini {{ background:#FFF5F5; border-radius:10px; padding:10px; font-size:12px; color:#000000; line-height:1.45; }}
      @media (max-width:600px) {{ .grid2 {{ grid-template-columns:1fr; }} .face {{ padding:16px; }} }}
    </style>
    <div class="scene">
      <div id="fc" class="card" onclick="this.classList.toggle('flipped')">
        <div class="face front">
          <div class="meta"><span>{topic}</span> · Tingkat {diff}</div>
          <div>
            <div class="q-text">{q}</div>
            <div id="hintBox" class="hint-box" onclick="event.stopPropagation()"><b>Petunjuk:</b> {h}</div>
          </div>
          <div style="display:flex;justify-content:space-between;align-items:center;border-top:1px solid #FEE2E2;padding-top:12px;">
            <button class="btn-hint" onclick="event.stopPropagation(); const b=document.getElementById('hintBox'); b.style.display=(b.style.display==='block'?'none':'block');">💡 Intip Petunjuk</button>
            <span style="font-size:12px;color:#000000;font-weight:600;">Klik kartu untuk membalik ↻</span>
          </div>
        </div>
        <div class="face back">
          <div class="meta"><span style="color:#000000;">Pembahasan Analitik</span> · {topic}</div>
          <div class="ans-text">{a}</div>
          <div class="formula-box">
            <div style="font-size:11px;color:#000000;margin-bottom:3px;">Persamaan Kunci</div>
            <div class="formula-val">{f}</div>
          </div>
          <div class="grid2">
            <div class="mini"><b>Contoh Hitungan:</b><br>{ex}</div>
            <div class="mini"><b>Catatan Praktikum:</b><br>{tip}</div>
          </div>
        </div>
      </div>
    </div>
    """
    components.html(html_code, height=420, scrolling=True)


# ==============================================================================
# SIDEBAR: TUJUAN APLIKASI & PILIHAN TOPIK
# ==============================================================================
all_cards = st.session_state.custom_cards + DEFAULT_FLASHCARDS
mastered_count = sum(1 for c in all_cards if st.session_state.mastery.get(c["id"]) == "mastered")

with st.sidebar:
    st.markdown("### 🧪 Card & Calc analyt!cs")
    st.caption("Prodi Nanoteknologi Pangan · Kimia Analitik")
    st.markdown(
        "**Dasar & Tujuan Aplikasi:**\n"
        "Membantu mahasiswa memahami konsep kimia analitik, perhitungan larutan, "
        "titrimetri & kurva titrasi, hingga gravimetri secara interaktif."
    )
    st.divider()
    topic_choice = st.radio(
        "🎯 Pilihan Topik Belajar",
        options=["all"] + list(TOPIC_LABELS.keys()),
        format_func=lambda k: "Semua Topik" if k == "all" else TOPIC_LABELS[k],
        key="sidebar_topic",
    )

# ==============================================================================
# POP-UP DIALOG INTERAKTIF (PEMBUKA, PROGRES BELAJAR, PANDUAN, PENCAPAIAN)
# ==============================================================================
@st.dialog("🧪 Selamat Datang di Card & Calc analyt!cs")
def show_welcome_popup():
    st.markdown(
        "**Media Pembelajaran Interaktif Kimia Analitik · Prodi Nanoteknologi Pangan**\n\n"
        "Pilih aktivitas belajar tanpa harus terus-terusan scroll:"
    )
    st.markdown(
        "- **🃏 Flashcard Konsep:** Kartu 3D interaktif + animasi Si NanoLabu saat dikuasai.\n"
        "- **🧮 Kalkulator & Simulator Lab:** Molaritas/Pengenceran, pH & Buffer, Kurva Titrasi, serta Gravimetri & Titrimetri.\n"
        "- **📝 Kuis Analitik:** Latihan soal lengkap dengan pembahasan rumus.\n"
        "- **📚 Referensi Lab:** Tabel pereaksi standar primer & trayek pH indikator."
    )
    st.progress(mastered_count / len(all_cards) if all_cards else 0.0)
    st.caption(f"Progres saat ini: **{mastered_count} / {len(all_cards)}** kartu dikuasai")
    c_w1, c_w2 = st.columns(2)
    with c_w1:
        if st.button("🚀 Mulai Belajar", type="primary", use_container_width=True):
            st.session_state.pending_toast = "Selamat belajar! Pilih tab atau topik di sidebar."
            st.rerun()
    with c_w2:
        if st.button("📊 Lihat Detail Progres", use_container_width=True):
            st.session_state.active_popup = "progress"
            st.rerun()


@st.dialog("📊 Progres Belajar & Penguasaan Topik")
def show_progress_popup():
    pct_mastered = round((mastered_count / len(all_cards)) * 100) if all_cards else 0
    learning_count = sum(1 for c in all_cards if st.session_state.mastery.get(c["id"]) == "learning")
    m1, m2, m3 = st.columns(3)
    m1.metric("Kartu Dikuasai", f"{mastered_count}/{len(all_cards)}")
    m2.metric("Perlu Diulang", f"{learning_count}")
    m3.metric("Persentase", f"{pct_mastered}%")
    st.progress(mastered_count / len(all_cards) if all_cards else 0.0)

    st.markdown("**Rincian per Topik:**")
    for t_key, t_label in TOPIC_LABELS.items():
        t_cards = [c for c in all_cards if c["topic"] == t_key]
        t_done = sum(1 for c in t_cards if st.session_state.mastery.get(c["id"]) == "mastered")
        st.caption(f"• **{t_label}:** {t_done} / {len(t_cards)} kartu dikuasai")

    st.divider()
    st.caption(f"📝 Kuis Analitik: Soal ke-{min(st.session_state.quiz_idx + 1, len(QUIZ_QUESTIONS))} dari {len(QUIZ_QUESTIONS)} · Skor: **{st.session_state.quiz_score}**")

    p1, p2 = st.columns(2)
    with p1:
        if st.button("✅ Lanjut Belajar", type="primary", use_container_width=True):
            st.rerun()
    with p2:
        if st.button("🔄 Reset Progres", use_container_width=True):
            st.session_state.mastery = {}
            st.session_state.card_idx = 0
            st.session_state.celebration = None
            st.session_state.pending_toast = "🔄 Progres belajar telah direset."
            st.rerun()


@st.dialog("🧭 Panduan & Rumus Cepat Modul")
def show_guide_popup():
    st.markdown(
        "**Ringkasan Rumus Inti Laboratorium:**\n"
        "- **Molaritas & Normalitas:** `M = mol / V(L)` · `N = M × n`\n"
        "- **Pengenceran:** `M₁ × V₁ = M₂ × V₂`\n"
        "- **Larutan Buffer Asam:** `pH = pKa + log₁₀([A⁻] / [HA])`\n"
        "- **Titrimetri (Volumetri):** `V₁ × N₁ = V₂ × N₂` · `%Kadar = [(V × N × BE) / (m_sampel × 1000)] × 100%`\n"
        "- **Gravimetri:** `FG = (a × Mr_analit) / (b × Mr_endapan)` · `%Kadar = (m_endapan × FG / m_sampel) × 100%`"
    )
    if st.button("Tutup Panduan", type="primary", use_container_width=True):
        st.rerun()


@st.dialog("🎉 Pencapaian Sesi Belajar!")
def show_celebration_popup():
    if st.session_state.celebration is not None:
        p_title, p_sub = st.session_state.celebration
    else:
        pct = round((st.session_state.quiz_score / len(QUIZ_QUESTIONS)) * 100)
        p_title = "🎉 Kuis Analitik Selesai!"
        p_sub = f"Skor akhir Anda: {pct}% ({st.session_state.quiz_score}/{len(QUIZ_QUESTIONS)} benar). Si NanoLabu bangga dengan hasil belajarmu!"
    render_celebration_banner(p_title, p_sub)
    if st.button("Lanjutkan Belajar", type="primary", use_container_width=True):
        st.rerun()


# ==============================================================================
# HEADER & BAR PROGRES + POP-UP & RESET DI ATAS (DI LUAR SIDEBAR)
# ==============================================================================
if st.session_state.pending_toast:
    st.toast(st.session_state.pending_toast, icon="🧪")
    st.session_state.pending_toast = None

st.title("Card & Calc analyt!cs")
st.caption("Media pembelajaran interaktif Kimia Analitik · Prodi Nanoteknologi Pangan dengan flashcard 3D, kalkulator lab, simulator titrasi, kuis, dan tabel referensi.")

bar_prog, bar_detail, bar_guide, bar_reset = st.columns([2.6, 1.0, 1.0, 1.0])
with bar_prog:
    st.progress(mastered_count / len(all_cards) if all_cards else 0.0)
    st.caption(f"Progres Belajar: **{mastered_count} / {len(all_cards)}** kartu sudah dikuasai")
with bar_detail:
    if st.button("📊 Progres", use_container_width=True):
        st.session_state.active_popup = "progress"
        st.rerun()
with bar_guide:
    if st.button("🧭 Panduan", use_container_width=True):
        st.session_state.active_popup = "guide"
        st.rerun()
with bar_reset:
    if st.button("🔄 Reset", use_container_width=True):
        st.session_state.mastery = {}
        st.session_state.card_idx = 0
        st.session_state.celebration = None
        st.session_state.pending_toast = "🔄 Progres belajar telah direset."
        st.rerun()

tab_fc, tab_calc, tab_quiz, tab_ref = st.tabs(
    ["🃏 Flashcard Konsep", "🧮 Kalkulator & Simulator Lab", "📝 Kuis Analitik", "📚 Referensi Lab"]
)

# ==============================================================================
# TAB 1: FLASHCARD INTERAKTIF
# ==============================================================================
with tab_fc:
    col_f1, col_f2 = st.columns([1.4, 1.6])
    with col_f1:
        active_topic_label = "Semua Topik" if topic_choice == "all" else TOPIC_LABELS[topic_choice]
        st.markdown(f"**Topik Aktif (dari Sidebar):** `{active_topic_label}`")
    with col_f2:
        search_q = st.text_input("Cari istilah / rumus", placeholder="Contoh: kurkumin, pKa, titrimetri...")

    filtered_cards = [
        c for c in all_cards
        if (topic_choice == "all" or c["topic"] == topic_choice)
        and (
            not search_q.strip()
            or search_q.lower() in (c["question"] + c["answer"] + c["formula"]).lower()
        )
    ]

    if st.session_state.celebration is not None:
        c_title, c_sub = st.session_state.celebration
        render_celebration_banner(c_title, c_sub)

    if not filtered_cards:
        st.info("Tidak ada kartu yang cocok dengan filter saat ini.")
    else:
        st.session_state.card_idx = min(st.session_state.card_idx, len(filtered_cards) - 1)
        curr = filtered_cards[st.session_state.card_idx]
        status_now = st.session_state.mastery.get(curr["id"], "new")

        st.caption(f"Kartu {st.session_state.card_idx + 1} dari {len(filtered_cards)} · Status: **{status_now.upper()}**")
        render_flip_card(curr)

        c1, c2, c3, c4, c5 = st.columns(5)
        with c1:
            if st.button("⬅️ Sebelumnya", use_container_width=True):
                st.session_state.celebration = None
                st.session_state.card_idx = (st.session_state.card_idx - 1) % len(filtered_cards)
                st.rerun()
        with c2:
            if st.button("➡️ Berikutnya", use_container_width=True):
                st.session_state.celebration = None
                st.session_state.card_idx = (st.session_state.card_idx + 1) % len(filtered_cards)
                st.rerun()
        with c3:
            if st.button("🔀 Acak", use_container_width=True):
                st.session_state.celebration = None
                st.session_state.card_idx = random.randint(0, len(filtered_cards) - 1)
                st.rerun()
        with c4:
            if st.button("🟠 Perlu Ulang", use_container_width=True):
                st.session_state.celebration = None
                st.session_state.mastery[curr["id"]] = "learning"
                st.session_state.card_idx = (st.session_state.card_idx + 1) % len(filtered_cards)
                st.session_state.pending_toast = "🟠 Kartu ditandai perlu diulang."
                st.rerun()
        with c5:
            if st.button("✅ Sudah Paham", type="primary", use_container_width=True):
                st.session_state.mastery[curr["id"]] = "mastered"
                new_mastered = sum(1 for c in all_cards if st.session_state.mastery.get(c["id"]) == "mastered")
                if new_mastered == len(all_cards):
                    st.session_state.celebration = (
                        "🎉 Luar Biasa! Semua Flashcard Sudah Dikuasai!",
                        f"Seluruh {len(all_cards)} kartu berhasil kamu taklukkan. Si NanoLabu ikut merayakan keberhasilanmu!",
                    )
                    st.session_state.active_popup = "celebration"
                else:
                    st.session_state.celebration = (
                        "✨ Kartu Sudah Dikuasai!",
                        f"Progresmu meningkat menjadi {new_mastered} dari {len(all_cards)} kartu. Lanjutkan ke kartu berikutnya!",
                    )
                    st.session_state.pending_toast = f"✨ Mantap! {new_mastered}/{len(all_cards)} kartu dikuasai."
                st.session_state.card_idx = (st.session_state.card_idx + 1) % len(filtered_cards)
                st.rerun()

    with st.expander("➕ Tambah Flashcard Pribadi"):
        with st.form("add_card_form", clear_on_submit=True):
            n_topic = st.selectbox("Topik", list(TOPIC_LABELS.keys()), format_func=lambda k: TOPIC_LABELS[k])
            n_diff = st.selectbox("Tingkat", ["Dasar", "Menengah", "Lanjut"])
            n_q = st.text_area("Pertanyaan")
            n_a = st.text_area("Jawaban Lengkap")
            n_f = st.text_input("Rumus Kunci", value="Sesuai prinsip kimia analitik")
            n_ex = st.text_input("Contoh Kasus (opsional)")
            if st.form_submit_button("Simpan Kartu", type="primary"):
                if n_q.strip() and n_a.strip():
                    st.session_state.custom_cards.insert(0, {
                        "id": f"custom-{int(datetime.now().timestamp())}",
                        "topic": n_topic,
                        "topicLabel": TOPIC_LABELS[n_topic],
                        "difficulty": n_diff,
                        "question": n_q.strip(),
                        "hint": "Identifikasi spesi dan kesetimbangannya.",
                        "answer": n_a.strip(),
                        "formula": n_f.strip(),
                        "example": n_ex.strip() or "-",
                        "labTip": "Catatan pribadi mahasiswa.",
                    })
                    st.success("Kartu baru ditambahkan!")
                    st.rerun()
                    # ==============================================================================
# TAB 2: KALKULATOR & SIMULATOR LABORATORIUM
# ==============================================================================
with tab_calc:
    calc_mode = st.radio(
        "Pilih Modul Kalkulator",
        [
            "Molaritas & Pengenceran",
            "pH & Larutan Buffer",
            "Simulator Kurva Titrasi",
            "Gravimetri & Titrimetri",
        ],
        horizontal=True,
    )

    if calc_mode == "Molaritas & Pengenceran":
        sub = st.radio(
            "Mode Perhitungan",
            ["Molaritas & N", "Pengenceran M₁V₁=M₂V₂"],
            horizontal=True,
            key="sub_molaritas",
        )
        if sub == "Molaritas & N":
            col_l, col_r = st.columns([1, 1.3])
            with col_l:
                mass = st.number_input("Massa Zat (gram)", min_value=0.0, value=2.0, step=0.1)
                mr = st.number_input("Massa Molar Mr (g/mol)", min_value=0.1, value=40.0, step=0.5)
                vol_ml = st.number_input("Volume Larutan (mL)", min_value=1.0, value=250.0, step=10.0)
                val = st.number_input("Faktor Ekivalen (n)", min_value=1, max_value=10, value=1)
            with col_r:
                vol_l = vol_ml / 1000.0
                mol = mass / mr
                molar = mol / vol_l
                norm = molar * val
                ppm = (mass * 1000.0) / vol_l
                m1_c, m2_c, m3_c = st.columns(3)
                m1_c.metric("Molaritas (M)", f"{molar:.4f}")
                m2_c.metric("Normalitas (N)", f"{norm:.4f}")
                m3_c.metric("Kadar (ppm)", f"{ppm:.1f}")
                st.code(f"1. n = {mass} / {mr} = {mol:.5f} mol\n2. M = {mol:.5f} / {vol_l:.3f} L = {molar:.4f} M\n3. N = {molar:.4f} × {val} = {norm:.4f} N")
        else:
            col_l, col_r = st.columns([1, 1.3])
            with col_l:
                m1_val = st.number_input("Konsentrasi Stok M₁ (M)", min_value=0.01, value=2.0, step=0.1)
                m2_val = st.number_input("Konsentrasi Target M₂ (M)", min_value=0.001, value=0.2, step=0.05)
                v2_val = st.number_input("Volume Akhir V₂ (mL)", min_value=1.0, value=250.0, step=10.0)
            with col_r:
                v1_val = (m2_val * v2_val) / m1_val
                pelarut = max(0.0, v2_val - v1_val)
                k1, k2 = st.columns(2)
                k1.metric("Volume Stok Dipipet (V₁)", f"{v1_val:.2f} mL")
                k2.metric("Akuades Ditambahkan", f"{pelarut:.2f} mL")
                if v1_val > v2_val:
                    st.warning("M₂ lebih besar dari stok M₁. Pengenceran tidak dapat menaikkan konsentrasi.")

    elif calc_mode == "pH & Larutan Buffer":
        col_l, col_r = st.columns([1, 1.3])
        with col_l:
            sys_ph = st.selectbox("Jenis Larutan", ["Asam Kuat", "Basa Kuat", "Asam Lemah", "Basa Lemah", "Buffer Asam (HA + A⁻)"])
            c_a = st.number_input("Konsentrasi Utama (M)", min_value=1e-5, value=0.10, format="%.4f")
            pka_v = 4.76
            c_conj = 0.10
            if sys_ph in ["Asam Lemah", "Basa Lemah", "Buffer Asam (HA + A⁻)"]:
                pka_v = st.number_input("Nilai pKa / pKb", min_value=0.5, max_value=13.5, value=4.76, step=0.05)
            if sys_ph == "Buffer Asam (HA + A⁻)":
                c_conj = st.number_input("Konsentrasi Basa Konjugasi [A⁻] (M)", min_value=0.001, value=0.10, step=0.01)

        with col_r:
            kw = 1e-14
            if sys_ph == "Asam Kuat":
                h_plus = (c_a + math.sqrt(c_a**2 + 4 * kw)) / 2
                ph_res = -math.log10(h_plus)
            elif sys_ph == "Basa Kuat":
                oh_min = (c_a + math.sqrt(c_a**2 + 4 * kw)) / 2
                ph_res = 14.0 + math.log10(oh_min)
            elif sys_ph == "Asam Lemah":
                ka = 10 ** (-pka_v)
                h_plus = (-ka + math.sqrt(ka**2 + 4 * ka * c_a)) / 2
                ph_res = -math.log10(max(h_plus, 1e-7))
            elif sys_ph == "Basa Lemah":
                kb = 10 ** (-pka_v)
                oh_min = (-kb + math.sqrt(kb**2 + 4 * kb * c_a)) / 2
                ph_res = 14.0 + math.log10(max(oh_min, 1e-7))
            else:
                ph_res = pka_v + math.log10(c_conj / c_a)

            ph_res = max(0.0, min(14.0, ph_res))
            p1, p2, p3 = st.columns(3)
            p1.metric("pH", f"{ph_res:.2f}")
            p2.metric("pOH", f"{14 - ph_res:.2f}")
            sifat = "Asam" if ph_res < 6.8 else ("Basa" if ph_res > 7.2 else "Netral")
            p3.metric("Sifat", sifat)

            # Visual spektrum pH dengan Plotly
            fig_ph = go.Figure(go.Indicator(
                mode="gauge+number",
                value=ph_res,
                title={"text": "Skala pH (0–14)"},
                gauge={
                    "axis": {"range": [0, 14]},
                    "bar": {"color": "#1C1917"},
                    "steps": [
                        {"range": [0, 4], "color": "#FCA5A5"},
                        {"range": [4, 6.5], "color": "#FDBA74"},
                        {"range": [6.5, 7.5], "color": "#6EE7B7"},
                        {"range": [7.5, 10.5], "color": "#7DD3FC"},
                        {"range": [10.5, 14], "color": "#A5B4FC"},
                    ],
                },
            ))
            fig_ph.update_layout(
                height=250,
                margin=dict(t=40, b=10, l=20, r=20),
                paper_bgcolor="#FFFFFF",
                plot_bgcolor="#FFFFFF",
                font=dict(color="#000000"),
            )
            st.plotly_chart(fig_ph, use_container_width=True)

    elif calc_mode == "Simulator Kurva Titrasi":
        col_l, col_r = st.columns([1, 1.5])
        with col_l:
            t_mode = st.selectbox("Sistem Titrasi", ["Asam Lemah + Basa Kuat", "Asam Kuat + Basa Kuat", "Basa Lemah + Asam Kuat"])
            t_ca = st.number_input("Kons. Analit (M)", min_value=0.01, max_value=2.0, value=0.10, step=0.01)
            t_va = st.number_input("Vol. Analit (mL)", min_value=5.0, max_value=100.0, value=25.0, step=5.0)
            t_cb = st.number_input("Kons. Titran (M)", min_value=0.01, max_value=2.0, value=0.10, step=0.01)
            t_pka = 4.76
            if t_mode != "Asam Kuat + Basa Kuat":
                t_pka = st.number_input("pKa / pKb Analit", min_value=1.0, max_value=11.0, value=4.76, step=0.1)

            v_eq = (t_ca * t_va) / t_cb
            max_vb = max(10.0, math.ceil((v_eq * 2) / 5.0) * 5.0)
            v_b = st.slider("Volume Titran Ditambahkan (mL)", 0.0, float(max_vb), min(float(v_eq / 2), float(max_vb)), step=0.2)
            ind_names = [d["Indikator"] for d in INDICATOR_DATA]
            ind_choice = st.selectbox("Indikator", ind_names, index=3)
            ind_obj = next(d for d in INDICATOR_DATA if d["Indikator"] == ind_choice)

        with col_r:
            vols = sorted(set(list(np.linspace(0, max_vb, 90)) + list(np.linspace(max(0, v_eq - 2), min(max_vb, v_eq + 2), 40))))
            phs = [calc_titration_ph(t_mode, t_ca, t_va, t_cb, v, t_pka) for v in vols]
            cur_ph = calc_titration_ph(t_mode, t_ca, t_va, t_cb, v_b, t_pka)
            eq_ph = calc_titration_ph(t_mode, t_ca, t_va, t_cb, v_eq, t_pka)

            c1, c2, c3 = st.columns(3)
            c1.metric("pH Saat Ini", f"{cur_ph:.2f}")
            c2.metric("Volume Ekivalen", f"{v_eq:.2f} mL")
            c3.metric("pH Ekivalen", f"{eq_ph:.2f}")

            fig = go.Figure()
            fig.add_hrect(
                y0=ind_obj["low"], y1=ind_obj["high"],
                fillcolor=ind_obj["base_hex"], opacity=0.18, line_width=0,
                annotation_text=f"Zona {ind_obj['Indikator']} ({ind_obj['low']}–{ind_obj['high']})",
            )
            fig.add_trace(go.Scatter(x=vols, y=phs, mode="lines", name="Kurva pH", line=dict(color="#EA580C", width=3)))
            fig.add_trace(go.Scatter(x=[v_eq], y=[eq_ph], mode="markers", name="Titik Ekivalen", marker=dict(color="#059669", size=10)))
            fig.add_trace(go.Scatter(x=[v_b], y=[cur_ph], mode="markers", name="Posisi Buret", marker=dict(color="#1C1917", size=12, line=dict(color="#FFFFFF", width=2))))
            fig.update_layout(
                xaxis_title="Volume Titran (mL)", yaxis_title="pH", yaxis_range=[0, 14],
                height=350, margin=dict(t=20, b=30, l=40, r=20),
                paper_bgcolor="#FFFFFF", plot_bgcolor="#FFFFFF", font=dict(color="#000000"),
            )
            st.plotly_chart(fig, use_container_width=True)

    else:
        sub_g = st.radio(
            "Pilih Analisis",
            ["Faktor Gravimetri", "Titrimetri (Volumetri)"],
            horizontal=True,
            key="sub_gravimetri",
        )
        if sub_g == "Faktor Gravimetri":
            g1, g2 = st.columns(2)
            with g1:
                m_sampel = st.number_input("Massa Sampel (g)", min_value=0.001, value=0.85, step=0.01)
                m_endap = st.number_input("Massa Endapan (g)", min_value=0.0, value=0.425, step=0.01)
                stoich_a = st.number_input("Koefisien Analit (a)", min_value=1, max_value=10, value=1)
            with g2:
                mr_a = st.number_input("Mr Analit (g/mol)", min_value=1.0, value=35.45)
                mr_p = st.number_input("Mr Endapan (g/mol)", min_value=1.0, value=143.32)
                stoich_b = st.number_input("Koefisien Endapan (b)", min_value=1, max_value=10, value=1)
            fg = (stoich_a * mr_a) / (stoich_b * mr_p)
            kadar = ((m_endap * fg) / m_sampel) * 100.0
            r1, r2, r3 = st.columns(3)
            r1.metric("Faktor Gravimetri", f"{fg:.4f}")
            r2.metric("Massa Analit", f"{m_endap * fg:.4f} g")
            r3.metric("% Kadar Analit", f"{kadar:.2f}%")
        else:
            t1, t2 = st.columns(2)
            with t1:
                v_titran = st.number_input("Volume Titran (mL)", min_value=0.01, value=15.0, step=0.5)
                n_titran = st.number_input("Normalitas Titran (N)", min_value=0.001, value=0.100, step=0.01, format="%.3f")
                v_aliquot = st.number_input("Volume Aliquot Analit (mL)", min_value=0.1, value=25.0, step=1.0)
            with t2:
                be_analit = st.number_input("Bobot Ekivalen Analit BE (g/ek)", min_value=0.1, value=64.04, step=0.5)
                m_sampel_t = st.number_input("Massa Sampel Total (g)", min_value=0.001, value=1.00, step=0.1)

            mek_t = v_titran * n_titran
            n_analit = mek_t / v_aliquot
            massa_analit_mg = mek_t * be_analit
            kadar_t = (massa_analit_mg / (m_sampel_t * 1000.0)) * 100.0

            k1, k2, k3 = st.columns(3)
            k1.metric("Normalitas Analit (N)", f"{n_analit:.4f} N")
            k2.metric("Massa Analit", f"{massa_analit_mg:.2f} mg")
            k3.metric("% Kadar Analit", f"{kadar_t:.2f}%")
            st.code(
                f"1. N_analit = (V_titran × N_titran) / V_aliquot = ({v_titran} × {n_titran:.3f}) / {v_aliquot} = {n_analit:.4f} N\n"
                f"2. Massa analit = ({v_titran} × {n_titran:.3f}) mek × {be_analit} = {massa_analit_mg:.2f} mg\n"
                f"3. % Kadar = ({massa_analit_mg:.2f} mg / {m_sampel_t * 1000:.1f} mg) × 100% = {kadar_t:.2f}%"
            )


# ==============================================================================
# TAB 3: KUIS ANALITIK
# ==============================================================================
with tab_quiz:
    q_idx = st.session_state.quiz_idx
    if q_idx >= len(QUIZ_QUESTIONS):
        pct = round((st.session_state.quiz_score / len(QUIZ_QUESTIONS)) * 100)
        st.balloons()
        render_celebration_banner(
            "🎉 Kuis Analitik Selesai Dikuasai!",
            f"Skor akhir Anda: {pct}% ({st.session_state.quiz_score}/{len(QUIZ_QUESTIONS)} benar). Si NanoLabu bangga dengan hasil belajarmu!",
        )
        if not st.session_state.quiz_popup_shown:
            st.session_state.quiz_popup_shown = True
            st.session_state.celebration = (
                "🎉 Kuis Analitik Selesai Dikuasai!",
                f"Skor akhir Anda: {pct}% ({st.session_state.quiz_score}/{len(QUIZ_QUESTIONS)} benar). Si NanoLabu bangga dengan hasil belajarmu!",
            )
            st.session_state.active_popup = "celebration"
        if st.button("Ulangi Kuis", type="primary"):
            st.session_state.quiz_idx = 0
            st.session_state.quiz_score = 0
            st.session_state.quiz_answered = None
            st.session_state.quiz_popup_shown = False
            st.rerun()
    else:
        q_item = QUIZ_QUESTIONS[q_idx]
        st.caption(f"{q_item['topicLabel']} · Soal {q_idx + 1} dari {len(QUIZ_QUESTIONS)} · Skor sementara: {st.session_state.quiz_score}")
        st.subheader(q_item["question"])

        picked = st.radio("Pilih jawaban:", q_item["options"], index=None, key=f"radio_{q_item['id']}")
        if st.button("Periksa Jawaban", type="primary", disabled=(picked is None or st.session_state.quiz_answered is not None)):
            ans_idx = q_item["options"].index(picked)
            st.session_state.quiz_answered = ans_idx
            if ans_idx == q_item["correctIndex"]:
                st.session_state.quiz_score += 1
                st.session_state.pending_toast = "● Jawaban Benar!"
            else:
                st.session_state.pending_toast = "▲ Belum tepat — cek pembahasan di bawah."
            st.rerun()

        if st.session_state.quiz_answered is not None:
            if st.session_state.quiz_answered == q_item["correctIndex"]:
                st.success(f"● Jawaban Benar! Rumus: `{q_item['formula']}`\n\n{q_item['explanation']}")
            else:
                st.error(f"▲ Belum tepat. Jawaban benar: **{q_item['options'][q_item['correctIndex']]}**\n\nRumus: `{q_item['formula']}`\n\n{q_item['explanation']}")
            if st.button("Soal Berikutnya ➡️"):
                st.session_state.quiz_idx += 1
                st.session_state.quiz_answered = None
                st.rerun()


# ==============================================================================
# TAB 4: TABEL REFERENSI LAB
# ==============================================================================
with tab_ref:
    st.subheader("Daftar Pereaksi & Standar Primer Laboratorium")
    st.table(pd.DataFrame(REAGENT_DATA))

    st.subheader("Tabel Trayek pH Indikator Asam-Basa")
    st.table(pd.DataFrame(INDICATOR_DATA)[["Indikator", "Trayek pH", "Warna Asam", "Warna Basa"]])

# ==============================================================================
# RENDER POP-UP AKTIF (PALING AKHIR AGAR HANYA 1 DIALOG PER RERUN)
# ==============================================================================
popup_now = st.session_state.active_popup
st.session_state.active_popup = None
if popup_now == "welcome":
    show_welcome_popup()
elif popup_now == "progress":
    show_progress_popup()
elif popup_now == "guide":
    show_guide_popup()
elif popup_now == "celebration":
    show_celebration_popup()
