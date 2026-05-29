import streamlit as st

st.set_page_config(
    page_title = "Mathematical Geometry",
    page_icon = "📐"
)

with st.sidebar:
    col1, col2, col3 = st.columns([1,2,1])
    with col2:
        st.image("delta.png", width=600)
    st.title("Mathematical Geometry")
    pilihan = st.selectbox("Pilihan Bangun Datar", ["Persegi", "Persegi Panjang", "Lingkaran"])
    st.caption("Dibuat dengan :fire: oleh Mohammad Difa Saputra")

match pilihan:
    case "Persegi":
        st.title("Persegi")
        st.markdown("Menghitung `luas` dan `keliling` persegi")
        sisi = st.number_input("Masukan sisi")
        if st.button("Hitung", type="primary"):
            luas = sisi * sisi
            keliling = 4 * sisi
            #st.success(f"Luas Persegi Adalah {luas:.2f} dan kelilingnya adalah {keliling:.2f}")
            col1, col2 = st.columns([2,2])
            with col1:
                st.metric("Luas", value=luas, border=True)
            with col2:
                st.metric("Keliling", value=keliling, border=True)
            st.snow()


    case "Persegi Panjang":
        st.title("Persegi Panjang")
        st.markdown("Menghitung `luas`dan `keliling` persegi panjang")
        panjang = st.number_input("Masukan panjang")
        lebar = st.number_input("Masukan lebar")
        if st.button("Hitung", type="primary"):
            luas = panjang * lebar
            keliling = 2 * (panjang + lebar)
            st.success(f"Luas Persegi Panjang Adalah {luas:.2f} dan kelilingnya adalah {keliling:.2f}")
            st.snow()

    case "Lingkaran":
        st.title("Lingkaran")
        st.markdown("Menghitung `luas` dan `keliling` lingkaran")
        jarijari = st.number_input("Masukan Jari-Jari")
        if st.button("Hitung", type="primary"):
            luas = 3.14 * jarijari * jarijari
            keliling = 2 * 3.14 * jarijari
            st.success(f"Luas Lingkaran Adalah {luas:.2f} dan kelilingnya adalah {keliling:.2f}")
            st.balloons()

    case _:
        st.warning("Pilih salah satu bangun datar di sidebar!")