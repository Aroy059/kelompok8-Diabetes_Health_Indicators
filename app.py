"""
Praktikum Streamlit Bab 2 (gabungan) - Dataset Diabetes
Jalankan:  streamlit run app.py   (dari dalam folder bab2)
Setiap latihan = satu fungsi = satu halaman pada menu sidebar.
"""
import html
import time
from pathlib import Path

import altair as alt
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st
from PIL import Image

BASE = Path(__file__).parent

# >>> EDIT DI SINI: isi nama dan NIM anggota kelompok <<<
ANGGOTA = [
    ("Roiyan Zarkon", "NIM 241011400149"),
    ("Yunike Nadia", "NIM 241011400661"),
    ("Zaydan Asfar", "NIM 241011400681"),
]
df = pd.read_csv(BASE / "data_diabet.csv", sep=";")


# ======================= 2.1 DASAR STREAMLIT =======================
def p_2_1a():
    st.write('Hello World!')


def p_2_1b():
    st.write(len(df))
    st.write(df.head())


# ======================= 2.2 ELEMEN TEKS =======================
def p_2_2a():
    st.markdown("Hasil prediksi :red[Diabetes], dan ini **:blue[Tidak Diabetes]** dicetak tebal.")
    st.markdown(":green[$\\sqrt{x^2+y^2}=1$] adalah identitas Pythagoras. :pencil:")


def p_2_2b():
    st.title('ANALISIS DATA DIABETES')
    st.title('WEB DEVELOPMENT FOR MACHINE LEARNING')


def p_2_2c():
    st.header('Ini adalah Header')
    st.header('Dataset diabetes dengan _italics_ :blue[colors] dan :sunglasses:')


def p_2_2d():
    st.subheader('Ini adalah sub Header')
    st.subheader('Atribut pasien dengan _italics_ :blue[colors] dan :sunglasses:')


def p_2_2e():
    st.caption('Dataset: 2768 data pasien dengan 10 kolom (data_diabet.csv)')


def p_2_2f():
    code = '''import pandas as pd
df = pd.read_csv("data_diabet.csv", sep=";")
print(df.shape)'''
    st.code(code, language='python')
    st.code('jumlah_data = 2768')


def p_2_2g():
    st.text("Dataset ini berisi 200 data pasien dan 10 atribut")


def p_2_2h():
    st.latex(r'''BMI = \frac{berat\ badan\ (kg)}{tinggi\ badan\ (m)^2}''')


def p_2_2i():
    st.header('Ini halaman header')
    st.divider()
    st.subheader('Ini halaman subheader')


# ======================= 2.3 MENAMPILKAN DATA =======================
def p_2_3a():
    st.title('Belajar DataFrame')
    st.dataframe(df)


def p_2_3b():
    st.title('Belajar Membuat Tabel')
    st.table(df.head(10))


def p_2_3c():
    g1 = df[df['Outcome'] == 1]['Glucose'].mean()
    g0 = df[df['Outcome'] == 0]['Glucose'].mean()
    st.metric(label="Rata-rata Glucose (Diabetes)", value=f"{g1:.1f}",
              delta=f"{g1-g0:.1f} dari non-diabetes")
    st.caption('Di bawah ini kombinasi st.metric() dengan st.columns()')
    st.divider()
    kolom1, kolom2, kolom3 = st.columns(3)
    kolom1.metric("Rata-rata BMI", f"{df['BMI'].mean():.1f}")
    kolom2.metric("Rata-rata Usia", f"{df['Age'].mean():.1f} th")
    kolom3.metric("Persentase Diabetes", f"{df['Outcome'].mean()*100:.0f}%")


def p_2_3d():
    st.json({
        'Nama Dataset': 'Data Diabetes',
        'Jumlah Baris': int(df.shape[0]),
        'Jumlah Kolom': int(df.shape[1]),
        'Atribut': list(df.columns),
        'Target': 'Outcome (0 = tidak diabetes, 1 = diabetes)',
    })


# ======================= 2.4 MENAMPILKAN GRAFIK =======================
def _data_grafik(n=20):
    return df[['Glucose', 'BloodPressure', 'BMI']].head(n)


def p_2_4a():
    chart_data = _data_grafik()
    st.table(chart_data.head(5))
    st.line_chart(chart_data)


def p_2_4b():
    chart_data = _data_grafik()
    st.table(chart_data.head(5))
    st.area_chart(chart_data)


def p_2_4c():
    chart_data = _data_grafik()
    st.table(chart_data.head(5))
    st.bar_chart(chart_data)


def p_2_4d():
    c = alt.Chart(df).mark_circle().encode(
        x='Glucose', y='BMI', size='Age', color='Outcome:N',
        tooltip=['Glucose', 'BMI', 'Age', 'Outcome'])
    st.altair_chart(c, width="stretch")


def p_2_4e():
    chart = {
        "mark": "point",
        "encoding": {
            "x": {"field": "Glucose", "type": "quantitative"},
            "y": {"field": "BMI", "type": "quantitative"},
            "color": {"field": "Outcome", "type": "nominal"},
            "shape": {"field": "Outcome", "type": "nominal"},
        },
    }
    tab1, tab2 = st.tabs(["Streamlit theme (default)", "Vega-Lite native theme"])
    with tab1:
        st.vega_lite_chart(df, chart, theme="streamlit", width="stretch")
    with tab2:
        st.vega_lite_chart(df, chart, theme=None, width="stretch")


def p_2_4f():
    data = df.copy()
    data['Outcome'] = data['Outcome'].astype(str)
    fig = px.scatter(data, x="Glucose", y="BMI", size="Age",
                     color="Outcome", hover_name="Id", size_max=30)
    tab1, tab2 = st.tabs(["Streamlit theme (default)", "Plotly native theme"])
    with tab1:
        st.plotly_chart(fig, theme="streamlit", width="stretch")
    with tab2:
        st.plotly_chart(fig, theme=None, width="stretch")


def p_2_4g():
    # Dataset diabetes TIDAK memiliki kolom lintang/bujur.
    # Koordinat di bawah hanya ILUSTRASI (acak, sekitar Jakarta), bukan lokasi pasien.
    st.caption('Koordinat ilustrasi, bukan data pasien pada dataset')
    rng = np.random.default_rng(1)
    peta = pd.DataFrame(rng.standard_normal((200, 2)) / [200, 200] + [-6.2, 106.82],
                        columns=['lat', 'lon'])
    st.map(peta)


# ======================= 2.5 INPUT FORM =======================
def p_2_5a():
    if st.button('Klik Saya'):
        st.write('Selamat Belajar Button')
    else:
        st.write('Haiiii')


def p_2_5b():
    tampil = st.data_editor(df.head(10), num_rows="dynamic", width="stretch")


@st.cache_data
def convert_df(data):
    # mengubah dataframe menjadi csv
    return data.to_csv(index=False, sep=";").encode('utf-8')


def p_2_5c():
    csv = convert_df(df)
    st.download_button(
        label="Download data",
        data=csv,
        file_name='data.csv',
        mime='text/csv',
    )


def p_2_5d():
    if st.checkbox('Tampilkan dataset'):
        st.dataframe(df)
    pilih = st.radio("Pilih kelompok", ('Semua', 'Diabetes (1)', 'Tidak diabetes (0)'))
    st.write('Pilihan:', pilih)
    kolom = st.selectbox("Menu kolom", ('Glucose', 'BMI', 'Age'))
    st.write('Rata-rata', kolom, '=', round(df[kolom].mean(), 2))


def p_2_5e():
    options = st.multiselect('Kolom yang ditampilkan?', list(df.columns),
                             default=['Glucose', 'BMI'])
    st.write('Kamu Memilih:', options)
    if options:
        st.dataframe(df[options])


def p_2_5f():
    usia = st.slider('Berapa Usia Pasien?', int(df['Age'].min()), int(df['Age'].max()), 30)
    st.write('Usia dipilih', usia, 'tahun; jumlah pasien di atas usia ini:',
             int((df['Age'] > usia).sum()))
    nilai = st.slider('Pilih Interval DiabetesPedigreeFunction',
                      min_value=0.0, max_value=2.0, step=0.1, value=0.5)
    st.write('Nilai Interval yang dipilih adalah :', nilai)


def p_2_5g():
    opsi = ['Glucose', 'BloodPressure', 'BMI']
    pilih = st.select_slider('Kolom yang dianalisis', options=opsi)
    st.write('pilihan kamu', pilih, '| rata-rata:', round(df[pilih].mean(), 2))
    rentang = range(0, 9)
    pilihan = st.select_slider('Jumlah Kehamilan (Pregnancies)', options=rentang, value=2)
    st.write('pilihan kamu', pilihan, '| jumlah pasien:',
             int((df['Pregnancies'] == pilihan).sum()))


def p_2_5h():
    # ini adalah inputan text
    na = st.text_input('Nama Pasien :')
    st.write('nama yang diinputkan ', na)
    # ini adalah inputan nomor
    nomor = st.number_input('Masukkan kadar Glucose : ', min_value=0, max_value=200)
    st.write('angka yang dipilih ', nomor)
    # ini adalah inputan textarea
    txt = st.text_area('Masukkan Catatan Pemeriksaan')
    st.write('Inputan Textarea:', txt)


def p_2_5i():
    # contoh inputan tanggal
    a = st.date_input("Tanggal pemeriksaan")
    st.write('tanggal pemeriksaan', a)
    # contoh inputan waktu
    b = st.time_input("Jam pemeriksaan")
    st.write('jam pemeriksaan', b)


def p_2_5j():
    upload = st.file_uploader("Choose a CSV file", type="csv", accept_multiple_files=True)
    st.write('file yang diupload', upload)
    for f in upload:
        st.write(f.name)
        st.dataframe(pd.read_csv(f, sep=";"))


def p_2_5k():
    picture = st.camera_input("Pilih Gambar")
    if picture:
        st.image(picture)


def p_2_5l():
    warna = st.color_picker('warna', value='#00FFFF')
    st.write('ini adalah warna', warna)


# ======================= 2.6 MEDIA =======================
def p_2_6a():
    # Letakkan gambar milik Anda (bimbingan.jpg) satu folder dengan app.py
    file = BASE / 'bimbingan.jpg'
    if file.exists():
        st.image(Image.open(file), caption='ini adalah gambar')
    else:
        st.warning('File bimbingan.jpg belum ada. Letakkan gambar Anda di folder bab2.')


def p_2_6b():
    # Siapkan folder "audio" berisi file milik Anda: baby.mp3 dan baby.mp4
    mp3 = BASE / "audio" / "baby.mp3"
    mp4 = BASE / "audio" / "baby.mp4"
    if mp3.exists():
        st.audio(str(mp3))
    else:
        st.warning('File audio/baby.mp3 belum ada.')
    if mp4.exists():
        st.video(str(mp4))
    else:
        st.warning('File audio/baby.mp4 belum ada.')


# ======================= 2.7 LAYOUT & CONTAINER =======================
def p_2_7a():
    # Menggunakan notasi objek
    pilih = st.sidebar.selectbox("Pilih kolom yang ingin dilihat?", ("Glucose", "BMI", "Age"))
    # Menggunakan notasi "with"
    with st.sidebar:
        pilih_radio = st.radio("Pilih jenis tampilan", ("Tabel", "Grafik"))

    st.write('Kolom:', pilih, '| Tampilan:', pilih_radio)
    if pilih_radio == "Tabel":
        st.dataframe(df[[pilih]].head(20))
    else:
        st.line_chart(df[pilih].head(50))


def p_2_7b():
    col1, col2 = st.columns(2)
    with col1:
        st.table(_data_grafik(5))
    with col2:
        st.area_chart(_data_grafik(20))


def p_2_7c():
    tab1, tab2 = st.tabs(["📈 Chart", "🗃 Data"])
    data = df['Glucose'].head(30)
    tab1.subheader("contoh tab dengan grafik")
    tab1.line_chart(data)
    tab2.subheader("contoh tab dengan data")
    tab2.write(data)


def p_2_7d():
    # cara pertama menggunakan with
    with st.expander("Klik untuk melihat Expander"):
        st.write('ini adalah contoh expander')
        st.bar_chart(df['Outcome'].value_counts())
    # cara kedua menggunakan objek
    klik = st.expander("Klik untuk melihat Expander 2")
    klik.write('ini adalah contoh expander')
    klik.bar_chart(df['Outcome'].value_counts())


def p_2_7e():
    # cara pertama menggunakan with
    with st.container():
        st.write("ini didalam container")
    st.write("ini diluar container")
    # cara kedua menggunakan objek
    klik = st.container()
    klik.write('ini adalah contoh container')
    klik.bar_chart(df['Outcome'].value_counts())


def p_2_7f():
    # cara pertama menggunakan with
    with st.empty():
        for seconds in range(10):
            st.write(f"⏳ {seconds} detik akan selesai")
            time.sleep(1)
        st.write("✔️ 10 detik sudah selesai!")
    # cara kedua menggunakan objek
    klik = st.empty()
    for detik in range(10):
        klik.write(f"⏳ {detik} detik kedua akan selesai")
        time.sleep(1)
    klik.write("✔️ 10 detik kedua sudah selesai!")


# ======================= 2.8 CONTROL FLOW =======================
def p_2_8a():
    st.title("Aplikasi Streamlit")
    # Menghentikan eksekusi aplikasi dan menampilkan pesan
    if st.button("Stop Aplikasi"):
        st.warning("Aplikasi dihentikan!")
        st.stop()
    # Kode di bawah ini tidak akan dieksekusi jika st.stop() dijalankan
    st.write("Baris ini tidak akan dieksekusi jika aplikasi dihentikan.")


def p_2_8b():
    # Membuat form dengan st.form()
    with st.form("Formulir Pasien"):
        nama = st.text_input("Nama")
        umur = st.number_input("Umur", min_value=0, max_value=100, step=1)
        alamat = st.text_area("Alamat")
        submit_button = st.form_submit_button(label="Submit")

    # Menampilkan hasil form setelah tombol submit ditekan
    if submit_button:
        st.write("Nama:", nama)
        st.write("Umur:", umur)
        st.write("Alamat:", alamat)


def p_2_8c():
    st.title("Aplikasi Dasar Streamlit Formulir")
    with st.form("Formulir Data Pasien"):
        col1, col2 = st.columns(2)
        with col1:
            nama = st.text_input("Nama")
            umur = st.number_input("Umur", min_value=0, max_value=100, step=1)
            alamat = st.text_area("Alamat")
            riwayat = st.selectbox("Riwayat keluarga diabetes", ["Tidak ada", "Ada"])
        with col2:
            keluhan = st.multiselect("Keluhan", ["Sering haus", "Sering lelah", "Berat badan turun"])
            glucose = st.number_input("Glucose", min_value=0, max_value=200, step=1)
            tekanan = st.number_input("BloodPressure", min_value=0, max_value=130, step=1)
            bmi = st.number_input("BMI", min_value=0.0, max_value=60.0, step=0.1)
        submit_button = st.form_submit_button(label="Submit")

    if submit_button:
        st.write("Data Pasien:")
        st.write("Nama:", nama)
        st.write("Umur:", umur)
        st.write("Alamat:", alamat)
        st.write("Riwayat:", riwayat)
        st.write("Keluhan:", keluhan)
        st.write("Rata-rata (Glucose, BloodPressure, BMI) pasien:",
                 round((glucose + tekanan + bmi) / 3, 2))
        st.write("Rata-rata Glucose pada dataset:", round(df['Glucose'].mean(), 2))


def p_2_8d():
    st.title("Aplikasi Dasar Streamlit")
    # Mengambil input dari pengguna
    nama = st.text_input("Nama")
    umur = st.number_input("Umur", min_value=0, max_value=100, step=1)

    # Menambahkan tombol rerun
    rerun_button = st.button("Rerun")

    # Mengeksekusi ulang aplikasi jika tombol rerun ditekan
    if rerun_button:
        st.rerun()

    # Menampilkan hasil input
    st.write("Nama:", nama)
    st.write("Umur:", umur)


# ======================= BAB 1 =======================
def p_1_3():
    st.title('Aplikasi Pertama Streamlit')


# ======================= MENU LATIHAN =======================
MENU_BAB1 = {
    "Bab 1 Pengenalan Streamlit": [
        (p_1_3, "1.3 Aplikasi pertama (st.title)"),
    ],
}
MENU = {
    "2.1 Dasar Streamlit": [
        (p_2_1a, "2.1a st.write (Hello World)"),
        (p_2_1b, "2.1b st.write (DataFrame)"),
    ],
    "2.2 Elemen Teks": [
        (p_2_2a, "2.2a st.markdown"), (p_2_2b, "2.2b st.title"),
        (p_2_2c, "2.2c st.header"), (p_2_2d, "2.2d st.subheader"),
        (p_2_2e, "2.2e st.caption"), (p_2_2f, "2.2f st.code"),
        (p_2_2g, "2.2g st.text"), (p_2_2h, "2.2h st.latex"),
        (p_2_2i, "2.2i st.divider"),
    ],
    "2.3 Menampilkan Data": [
        (p_2_3a, "2.3a st.dataframe"), (p_2_3b, "2.3b st.table"),
        (p_2_3c, "2.3c st.metric"), (p_2_3d, "2.3d st.json"),
    ],
    "2.4 Menampilkan Grafik": [
        (p_2_4a, "2.4a st.line_chart"), (p_2_4b, "2.4b st.area_chart"),
        (p_2_4c, "2.4c st.bar_chart"), (p_2_4d, "2.4d st.altair_chart"),
        (p_2_4e, "2.4e st.vega_lite_chart"), (p_2_4f, "2.4f st.plotly_chart"),
        (p_2_4g, "2.4g st.map"),
    ],
    "2.5 Input Form": [
        (p_2_5a, "2.5a st.button"), (p_2_5b, "2.5b st.data_editor"),
        (p_2_5c, "2.5c st.download_button"),
        (p_2_5d, "2.5d checkbox, radio, selectbox"), (p_2_5e, "2.5e st.multiselect"),
        (p_2_5f, "2.5f st.slider"), (p_2_5g, "2.5g st.select_slider"),
        (p_2_5h, "2.5h text, number, textarea"), (p_2_5i, "2.5i date, time"),
        (p_2_5j, "2.5j st.file_uploader"), (p_2_5k, "2.5k st.camera_input"),
        (p_2_5l, "2.5l st.color_picker"),
    ],
    "2.6 Media": [
        (p_2_6a, "2.6a st.image"), (p_2_6b, "2.6b st.audio dan st.video"),
    ],
    "2.7 Layout dan Container": [
        (p_2_7a, "2.7a st.sidebar"), (p_2_7b, "2.7b st.columns"),
        (p_2_7c, "2.7c st.tabs"), (p_2_7d, "2.7d st.expander"),
        (p_2_7e, "2.7e st.container"), (p_2_7f, "2.7f st.empty"),
    ],
    "2.8 Control Flow": [
        (p_2_8a, "2.8a st.stop"), (p_2_8b, "2.8b st.form"),
        (p_2_8c, "2.8c st.form_submit_button"), (p_2_8d, "2.8d st.rerun"),
    ],
}
DESKRIPSI = {
    "Bab 1 Pengenalan Streamlit": "Instalasi dan aplikasi pertama Streamlit.",
    "2.1 Dasar Streamlit": "Menampilkan teks, angka, dan DataFrame dengan st.write.",
    "2.2 Elemen Teks": "Judul, header, keterangan, kode, rumus, dan pemisah.",
    "2.3 Menampilkan Data": "Dataset sebagai tabel, metrik, dan JSON.",
    "2.4 Menampilkan Grafik": "Grafik bawaan, Altair, Vega-Lite, Plotly, dan peta.",
    "2.5 Input Form": "Tombol, pilihan, penggeser, isian, unggah, kamera, warna.",
    "2.6 Media": "Gambar, audio, dan video.",
    "2.7 Layout dan Container": "Sidebar, kolom, tab, expander, container, empty.",
    "2.8 Control Flow": "Stop, form, submit, dan rerun.",
}
IKON = {
    "Bab 1 Pengenalan Streamlit": ":material/rocket_launch:",
    "2.1 Dasar Streamlit": ":material/play_arrow:",
    "2.2 Elemen Teks": ":material/text_fields:",
    "2.3 Menampilkan Data": ":material/table_chart:",
    "2.4 Menampilkan Grafik": ":material/bar_chart:",
    "2.5 Input Form": ":material/tune:",
    "2.6 Media": ":material/image:",
    "2.7 Layout dan Container": ":material/dashboard:",
    "2.8 Control Flow": ":material/alt_route:",
}


# ======================= TAMPILAN (CSS) =======================
SKY, CORAL = "#38bdf8", "#fb7185"      # warna: non-diabetes, diabetes


def inject_css():
    st.markdown("""<style>
.hero{background:linear-gradient(120deg,#1e1b4b 0%,#3730a3 55%,#7c3aed 100%);border-radius:20px;padding:36px 40px;margin-bottom:20px;position:relative;overflow:hidden}
.hero:after{content:"";position:absolute;right:-70px;top:-70px;width:260px;height:260px;border-radius:50%;background:radial-gradient(circle,rgba(251,113,133,.45),rgba(251,113,133,0) 70%)}
.hero .tag{color:#f0abfc;font-size:.72rem;letter-spacing:.16em;font-weight:800;text-transform:uppercase}
.hero h1{font-size:2.15rem;font-weight:800;margin:.35rem 0 .6rem 0;padding:0;color:#fff;line-height:1.2}
.hero p{color:#e0e7ff;font-size:1rem;max-width:780px;margin-bottom:14px}
.chip{display:inline-block;background:rgba(255,255,255,.14);border-radius:8px;padding:3px 12px;font-size:.8rem;margin:0 8px 6px 0;color:#fff}
.kpi{background:#141a33;border-left:4px solid #818cf8;border-radius:10px;padding:14px 18px}
.kpi.pos{border-left-color:#fb7185}.kpi.neg{border-left-color:#38bdf8}
.kpi .l{font-size:.7rem;letter-spacing:.1em;text-transform:uppercase;color:#aab4d8;font-weight:700}
.kpi .v{font-size:1.75rem;font-weight:800;color:#fff;line-height:1.35}
.kpi .s{font-size:.78rem;color:#8e99c4}
.member{background:#141a33;border-radius:12px;padding:14px 18px}
.member b{font-size:1rem}.member small{display:block;color:#8e99c4;margin-top:6px}
.fcard{border:1px solid rgba(129,140,248,.28);border-radius:12px;padding:16px 18px;height:100%;background:rgba(99,102,241,.07)}
.fcard h4{margin:0 0 2px 0;padding:0;font-size:1.02rem}
.fcard .n{color:#a5b4fc;font-size:.78rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase}
.fcard .d{color:#aab4d8;font-size:.85rem;margin:6px 0 10px 0}
.fcard .c{display:inline-block;background:rgba(129,140,248,.18);border-radius:6px;padding:2px 8px;margin:0 6px 6px 0;font-size:.76rem;color:#e0e7ff}
</style>""", unsafe_allow_html=True)


def _kpi(label, value, sub="", kelas=""):
    s = f'<div class="s">{html.escape(sub)}</div>' if sub else ""
    return (f'<div class="kpi {kelas}"><div class="l">{html.escape(label)}</div>'
            f'<div class="v">{html.escape(str(value))}</div>{s}</div>')


def _ringkas():
    """Ringkasan statistik yang dihitung langsung dari dataset."""
    fitur = [c for c in df.columns if c not in ('Id', 'Outcome')]
    rata = df.groupby('Outcome')[fitur].mean().T
    rata.columns = ['Non-diabetes', 'Diabetes']
    rata['Selisih (%)'] = (rata['Diabetes'] / rata['Non-diabetes'] - 1) * 100
    korelasi = df[fitur + ['Outcome']].corr()['Outcome'].drop('Outcome').sort_values()
    return fitur, rata, korelasi


# ======================= HALAMAN PENGANTAR =======================
def beranda():
    fitur, rata, korelasi = _ringkas()
    label = df['Outcome'].map({0: 'Non-diabetes', 1: 'Diabetes'})
    n_pos = int(df['Outcome'].sum())
    pos = n_pos / len(df) * 100
    kunci = korelasi.abs().idxmax()

    # --- Hero ---
    st.markdown(
        '<div class="hero"><div class="tag">Praktikum Streamlit · Analisis Data Diabetes</div>'
        f'<h1>Profil {len(df)} Pasien dan Faktor Risiko Diabetes</h1>'
        f'<p>Dari {len(df)} pasien pada dataset, {n_pos} ({pos:.0f}%) berlabel diabetes. '
        f'Atribut yang paling kuat berhubungan dengan label Outcome adalah <b>{kunci}</b> '
        f'(korelasi {korelasi[kunci]:.2f}). Seluruh angka di halaman ini dihitung langsung dari '
        'data_diabet.csv.</p>'
        '<span class="chip">Bab 1</span><span class="chip">Bab 2</span>'
        f'<span class="chip">{len(fitur)} atribut klinis</span><span class="chip">Pandas · Altair</span></div>',
        unsafe_allow_html=True)

    # --- Strip metrik ---
    k = st.columns(5)
    k[0].markdown(_kpi("Jumlah pasien", len(df), f"{df.shape[1]} kolom · {int(df.isna().sum().sum())} data kosong"), unsafe_allow_html=True)
    k[1].markdown(_kpi("Pasien diabetes", n_pos, f"{pos:.0f}% dari seluruh pasien", "pos"), unsafe_allow_html=True)
    k[2].markdown(_kpi("Rata-rata usia", f"{df['Age'].mean():.1f} th", f"rentang {df['Age'].min()}–{df['Age'].max()} th"), unsafe_allow_html=True)
    k[3].markdown(_kpi("Rata-rata BMI", f"{df['BMI'].mean():.1f}", f"diabetes {df[df.Outcome==1]['BMI'].mean():.1f} · non {df[df.Outcome==0]['BMI'].mean():.1f}"), unsafe_allow_html=True)
    k[4].markdown(_kpi("Rata-rata Glucose", f"{df['Glucose'].mean():.1f}", f"diabetes {rata.loc['Glucose','Diabetes']:.1f} · non {rata.loc['Glucose','Non-diabetes']:.1f}", "neg"), unsafe_allow_html=True)

    warna = alt.Scale(domain=['Non-diabetes', 'Diabetes'], range=[SKY, CORAL])

    # --- Profil pasien ---
    st.subheader("Profil pasien")
    c1, c2 = st.columns(2)
    with c1:
        st.caption("Jumlah pasien menurut label Outcome")
        hitung = label.value_counts().rename_axis('Label').reset_index(name='Jumlah')
        bar = alt.Chart(hitung).mark_bar(cornerRadiusEnd=6).encode(
            y=alt.Y('Label:N', title=None, sort=['Non-diabetes', 'Diabetes']),
            x=alt.X('Jumlah:Q', title='Jumlah pasien'),
            color=alt.Color('Label:N', scale=warna, legend=None),
            tooltip=['Label', 'Jumlah'])
        teks = bar.mark_text(align='left', dx=4, color='white').encode(text='Jumlah:Q')
        st.altair_chart((bar + teks).properties(height=300), width="stretch")
    with c2:
        st.caption("Sebaran usia pasien")
        data_usia = df.assign(Label=label)
        hist = alt.Chart(data_usia).mark_bar(opacity=0.9).encode(
            x=alt.X('Age:Q', bin=alt.Bin(maxbins=14), title='Usia (tahun)'),
            y=alt.Y('count()', title='Jumlah pasien'),
            color=alt.Color('Label:N', scale=warna, title=None),
            tooltip=[alt.Tooltip('count()', title='Jumlah')])
        st.altair_chart(hist.properties(height=300), width="stretch")

    # --- Perbedaan kelompok ---
    st.subheader("Diabetes vs non-diabetes")
    c3, c4 = st.columns([3, 2])
    with c3:
        st.caption("Rata-rata tiap atribut menurut kelompok")
        tabel = rata.round(2).reset_index().rename(columns={'index': 'Atribut'})
        st.dataframe(tabel, hide_index=True, width="stretch",
                     column_config={"Selisih (%)": st.column_config.NumberColumn(format="%.1f%%")})
        terbesar = rata['Selisih (%)'].abs().sort_values(ascending=False).head(3).index.tolist()
        st.caption("Selisih terbesar: " + ", ".join(
            f"{a} ({rata.loc[a, 'Selisih (%)']:+.0f}%)" for a in terbesar)
            + ". Nilai 0 yang tidak wajar ikut terhitung dalam rata-rata.")
    with c4:
        st.caption("Korelasi atribut dengan Outcome")
        kor = korelasi.rename_axis('Atribut').reset_index(name='r')
        kor['Arah'] = np.where(kor['r'] >= 0, 'Positif', 'Negatif')
        gk = alt.Chart(kor).mark_bar(cornerRadiusEnd=4).encode(
            y=alt.Y('Atribut:N', sort='-x', title=None),
            x=alt.X('r:Q', title='Korelasi (r)'),
            color=alt.Color('Arah:N', scale=alt.Scale(domain=['Positif', 'Negatif'], range=[CORAL, SKY]), legend=None),
            tooltip=['Atribut', alt.Tooltip('r:Q', format='.3f')])
        st.altair_chart(gk.properties(height=300), width="stretch")

    # --- Kualitas data ---
    st.subheader("Catatan kualitas data")
    st.caption("Tidak ada nilai kosong, tetapi ada nilai 0 yang secara medis tidak wajar (kemungkinan data hilang).")
    kolom_nol = ['Insulin', 'SkinThickness', 'BloodPressure', 'BMI', 'Glucose']
    kq = st.columns(len(kolom_nol))
    for col, nama in zip(kq, kolom_nol):
        n = int((df[nama] == 0).sum())
        col.markdown(_kpi(f"Nilai 0 · {nama}", f"{n} baris", f"{n/len(df)*100:.0f}% dari data"), unsafe_allow_html=True)

    # --- Anggota ---
    st.subheader("Anggota Kelompok")
    cols = st.columns(len(ANGGOTA))
    for col, (nama, nim) in zip(cols, ANGGOTA):
        col.markdown(f'<div class="member"><b>{html.escape(nama)}</b><small>{html.escape(nim)}</small></div>',
                     unsafe_allow_html=True)

    # --- Seluruh fitur ---
    total = sum(len(v) for v in list(MENU_BAB1.values()) + list(MENU.values()))
    st.subheader(f"Seluruh fitur aplikasi ({total} latihan)")
    st.write("Pilih latihan pada menu sidebar. Setiap latihan memakai dataset diabetes ini dan berdiri sendiri sebagai satu halaman.")
    grup = list({**MENU_BAB1, **MENU}.items())
    for i in range(0, len(grup), 3):
        cols = st.columns(3)
        for col, (nama, daftar) in zip(cols, grup[i:i+3]):
            chips = "".join(f'<span class="c">{html.escape(t.split(" ", 1)[1])}</span>' for _, t in daftar)
            col.markdown(
                f'<div class="fcard"><div class="n">{len(daftar)} latihan</div>'
                f'<h4>{html.escape(nama)}</h4><div class="d">{html.escape(DESKRIPSI[nama])}</div>{chips}</div>',
                unsafe_allow_html=True)
            col.write("")


def tentang_dataset():
    st.title("Tentang Dataset")
    st.caption("data_diabet.csv · pemisah titik koma (;)")
    k = st.columns(3)
    k[0].metric("Jumlah baris", len(df))
    k[1].metric("Jumlah kolom", df.shape[1])
    k[2].metric("Data kosong", int(df.isna().sum().sum()))
    ket = {
        "Id": "Nomor urut data", "Pregnancies": "Jumlah kehamilan", "Glucose": "Kadar glukosa",
        "BloodPressure": "Tekanan darah", "SkinThickness": "Ketebalan lipatan kulit",
        "Insulin": "Kadar insulin", "BMI": "Indeks massa tubuh",
        "DiabetesPedigreeFunction": "Skor riwayat keturunan diabetes", "Age": "Usia (tahun)",
        "Outcome": "Target: 0 = tidak diabetes, 1 = diabetes",
    }
    info = pd.DataFrame({
        "Atribut": df.columns, "Tipe": [str(t) for t in df.dtypes],
        "Minimum": df.min().values, "Maksimum": df.max().values,
        "Rata-rata": df.mean().round(2).values, "Keterangan": [ket[c] for c in df.columns],
    })
    st.dataframe(info, hide_index=True, width="stretch")
    st.subheader("Cuplikan data")
    st.dataframe(df.head(10), hide_index=True, width="stretch")
    nol = {c: int((df[c] == 0).sum()) for c in ['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI']}
    st.info("Catatan: nilai 0 pada kolom berikut secara medis tidak wajar dan kemungkinan data hilang: "
            + ", ".join(f"{c} ({n} baris)" for c, n in nol.items())
            + ". Pembersihan data bukan bagian Bab 1 dan Bab 2.")


# ======================= NAVIGASI (SIDEBAR) =======================
def bangun_halaman():
    def halaman(grup, daftar, awal=""):
        return [st.Page(fn, title=judul, url_path=awal + fn.__name__[2:]) for fn, judul in daftar]

    nav = {"Pengantar": [
        st.Page(beranda, title="Beranda", icon=":material/home:", url_path="beranda", default=True),
        st.Page(tentang_dataset, title="Tentang Dataset", icon=":material/database:", url_path="dataset"),
    ]}
    for grup, daftar in {**MENU_BAB1, **MENU}.items():
        nav[grup] = [st.Page(fn, title=judul, icon=IKON[grup], url_path="p" + fn.__name__[2:])
                     for fn, judul in daftar]
    return nav


if __name__ == "__main__":
    st.set_page_config(page_title="Praktikum Streamlit · Dataset Diabetes",
                       page_icon="🩺", layout="wide")
    inject_css()
    with st.sidebar:
        st.divider()
        st.markdown("**Anggota Kelompok**")
        st.caption("Praktikum Streamlit · Dataset Diabetes")
        for nama, nim in ANGGOTA:
            st.caption(f"{nama} · {nim}")
    st.navigation(bangun_halaman(), expanded=True).run()
