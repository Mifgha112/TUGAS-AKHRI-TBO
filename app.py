import streamlit as st
from datetime import date

# ==========================
# KONFIGURASI HALAMAN
# ==========================
st.set_page_config(
    page_title="KreatifHub",
    page_icon="🎨",
    layout="centered"
)

# ==========================
# HEADER
# ==========================
st.title("🎨 KreatifHub: Asisten Freelancer Kreatif")

st.write("""
Aplikasi sederhana untuk membantu pelaku industri kreatif dalam:

✅ Menghitung estimasi biaya proyek

✅ Menyusun Creative Brief

✅ Konsultasi freelance melalui chatbot
""")

# ==========================
# TABS
# ==========================
tab1, tab2, tab3 = st.tabs([
    "💰 Kalkulator Biaya Proyek",
    "📝 Generator Creative Brief",
    "🤖 Freelancer Assistant"
])

# ====================================================
# TAB 1 : KALKULATOR BIAYA
# ====================================================
with tab1:

    st.header("💰 Kalkulator Estimasi Biaya")

    st.write(
        "Gunakan alat ini untuk menentukan harga layanan yang akan diberikan kepada klien."
    )

    col1, col2 = st.columns(2)

    with col1:

        layanan = st.selectbox(
            "Jenis Layanan",
            [
                "Desain Grafis",
                "Copywriting",
                "Video Editing",
                "UI/UX Design",
                "Social Media Management"
            ]
        )

        tarif_per_jam = st.number_input(
            "Tarif Dasar per Jam (Rp)",
            min_value=10000,
            value=100000,
            step=10000
        )

    with col2:

        jam_kerja = st.number_input(
            "Estimasi Waktu Pengerjaan (Jam)",
            min_value=1,
            value=15,
            step=1
        )

        kompleksitas = st.selectbox(
            "Tingkat Kompleksitas",
            [
                "Rendah (x1.0)",
                "Sedang (x1.2)",
                "Tinggi (x1.5)"
            ]
        )

    st.markdown("---")

    st.subheader("Ketentuan Revisi")

    revisi = st.slider(
        "Jumlah Revisi Gratis",
        min_value=0,
        max_value=5,
        value=2
    )

    biaya_revisi = st.number_input(
        "Biaya Revisi Tambahan (Rp)",
        min_value=0,
        value=75000,
        step=10000
    )

    if st.button("Hitung Estimasi Biaya", type="primary"):

        pengali = {
            "Rendah (x1.0)": 1.0,
            "Sedang (x1.2)": 1.2,
            "Tinggi (x1.5)": 1.5
        }

        biaya_dasar = tarif_per_jam * jam_kerja

        total_biaya = biaya_dasar * pengali[kompleksitas]

        st.success(
            f"### 💵 Estimasi Total Biaya: Rp {total_biaya:,.0f}"
        )

        st.info(
            f"""
### Detail Proyek

**Layanan:** {layanan}

**Tarif/Jam:** Rp {tarif_per_jam:,.0f}

**Jam Kerja:** {jam_kerja} Jam

**Kompleksitas:** {kompleksitas}

**Revisi Gratis:** {revisi} Kali

**Biaya Revisi Tambahan:** Rp {biaya_revisi:,.0f}
"""
        )

# ====================================================
# TAB 2 : CREATIVE BRIEF
# ====================================================
with tab2:

    st.header("📝 Generator Creative Brief")

    st.write(
        "Susun panduan proyek agar visi Anda dan klien sejalan sejak awal."
    )

    nama_klien = st.text_input(
        "Nama Klien / Perusahaan"
    )

    nama_proyek = st.text_input(
        "Nama Proyek"
    )

    deskripsi_proyek = st.text_area(
        "Latar Belakang & Tujuan Proyek",
        height=120
    )

    target_audiens = st.text_area(
        "Target Audiens",
        placeholder="Usia, minat, demografi..."
    )

    col3, col4 = st.columns(2)

    with col3:

        gaya_visual = st.text_input(
            "Gaya Visual / Tone of Voice",
            placeholder="Minimalis, Elegan, Ceria..."
        )

    with col4:

        tenggat_waktu = st.date_input(
            "Tenggat Waktu",
            date.today()
        )

    if st.button("Buat Dokumen Brief"):

        if not nama_klien or not nama_proyek:

            st.warning(
                "⚠️ Nama Klien dan Nama Proyek wajib diisi."
            )

        else:

            dokumen_brief = f"""
# CREATIVE BRIEF : {nama_proyek.upper()}

## INFORMASI UMUM

Klien : {nama_klien}

Deadline : {tenggat_waktu.strftime('%d %B %Y')}

-------------------------------------------------

## LATAR BELAKANG & TUJUAN

{deskripsi_proyek}

-------------------------------------------------

## TARGET AUDIENS

{target_audiens}

-------------------------------------------------

## GAYA VISUAL / TONE

{gaya_visual}

-------------------------------------------------

Dokumen ini dibuat sebagai panduan awal agar visi kreatif klien dan freelancer tetap selaras selama proses pengerjaan proyek.
"""

            st.markdown(dokumen_brief)

            st.download_button(
                label="⬇️ Download Creative Brief",
                data=dokumen_brief,
                file_name=f"Creative_Brief_{nama_proyek.replace(' ','_')}.txt",
                mime="text/plain"
            )

# ====================================================
# TAB 3 : CHATBOT
# ====================================================
with tab3:

    st.header("🤖 Freelancer Assistant")

    st.write(
        "Tanyakan seputar freelance, desain, branding, harga jasa, atau pengelolaan klien."
    )

    if "messages" not in st.session_state:
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": """
Halo 👋

Saya Freelancer Assistant.

Saya dapat membantu Anda terkait:

• Menentukan harga jasa
• Menghadapi klien
• Branding
• Desain grafis
• UI/UX
• Freelancing
"""
            }
        ]

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    prompt = st.chat_input(
        "Tulis pertanyaan Anda..."
    )

    if prompt:

        st.session_state.messages.append(
            {
                "role": "user",
                "content": prompt
            }
        )

        with st.chat_message("user"):
            st.markdown(prompt)

        text = prompt.lower()

        if "harga" in text:

            response = """
### Menentukan Harga Freelance

Rumus sederhana:

Harga = Tarif per Jam × Jam Kerja × Kompleksitas

Tambahkan biaya:

• Revisi
• Meeting
• Lisensi
• Aset Premium
• Biaya Mendesak
"""

        elif "klien" in text:

            response = """
### Tips Menghadapi Klien

✅ Gunakan kontrak kerja

✅ Tentukan revisi maksimal

✅ Tetapkan deadline

✅ Komunikasikan progress

✅ Gunakan Creative Brief
"""

        elif "branding" in text:

            response = """
### Branding

Branding mencakup:

• Logo

• Warna Brand

• Tipografi

• Identitas Visual

• Cara Komunikasi

Brand yang kuat lebih mudah dikenali pelanggan.
"""

        elif "desain" in text:

            response = """
### Tips Desain

• Gunakan maksimal 2-3 font

• Jaga konsistensi warna

• Gunakan whitespace

• Fokus pada pesan utama

• Gunakan hierarki visual
"""

        elif "ui" in text or "ux" in text:

            response = """
### Tips UI/UX

• Utamakan kemudahan pengguna

• Gunakan navigasi sederhana

• Pastikan responsif

• Gunakan desain konsisten

• Lakukan usability testing
"""

        elif "freelance" in text:

            response = """
### Tips Freelancer Pemula

1. Bangun portofolio
2. Tentukan niche
3. Gunakan kontrak kerja
4. Buat personal branding
5. Minta testimonial klien
"""

        else:

            response = f"""
Saya menerima pertanyaan:

"{prompt}"

Saat ini chatbot masih berbasis rule-based.

Anda dapat menambahkan OpenAI API atau Gemini API agar chatbot menjadi AI yang lebih pintar.
"""

        with st.chat_message("assistant"):
            st.markdown(response)

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": response
            }
        )

# ==========================
# FOOTER
# ==========================
st.markdown("---")
st.caption(
    "🎨 KreatifHub | Freelancer Toolkit dengan Kalkulator Biaya, Creative Brief, dan Chatbot Assistant"
)