import os
import requests
import streamlit as st
from dotenv import load_dotenv

# --- KONFIGURASI AWAL ---
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
BOOKS_API_KEY = os.getenv("BOOKS_API_KEY")

# --- FUNGSI PENCARIAN BUKU ---
def cari_buku(query):
    """
    Mencari buku menggunakan Google Books API berdasarkan query.
    """
    url = f"https://www.googleapis.com/books/v1/volumes?q={query}&key={BOOKS_API_KEY}"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        if "items" in data and len(data["items"]) > 0:
            book_info = data["items"][0]["volumeInfo"]
            judul = book_info.get("title", "Judul tidak ditemukan")
            penulis = book_info.get("authors", ["Penulis tidak ditemukan"])
            deskripsi = book_info.get("description", "Deskripsi tidak tersedia.")
            gambar_sampul = book_info.get("imageLinks", {}).get("thumbnail", "")
            return {
                "judul": judul,
                "penulis": ", ".join(penulis),
                "deskripsi": deskripsi,
                "gambar_sampul": gambar_sampul
            }
        else:
            return None
    except requests.exceptions.RequestException as e:
        st.error(f"Error saat request ke API: {e}")
        return None

# --- BAGIAN UTAMA APLIKASI STREAMLIT (USER INTERFACE) ---

st.set_page_config(page_title="E-book Explorer AI", layout="wide")
st.title("📚 E-book")
st.write("Temukan e-book favoritmu!")

# --- Form untuk Pencarian Langsung ---
with st.form("search_form"):
    query_buku = st.text_input("Masukkan judul atau penulis buku:")
    submitted = st.form_submit_button("Cari Buku")
    
    if submitted:
        if query_buku:
            with st.spinner(f"Mencari '{query_buku}'..."):
                hasil_buku = cari_buku(query_buku)
                
                if hasil_buku:
                    # Membuat layout 2 kolom untuk gambar dan teks
                    col1, col2 = st.columns([1, 3])
                    
                    with col1:
                        if hasil_buku["gambar_sampul"]:
                            st.image(hasil_buku["gambar_sampul"])
                        else:
                            st.info("Gambar sampul tidak tersedia.")
                    
                    with col2:
                        st.subheader(hasil_buku["judul"])
                        st.write(f"**Penulis:** {hasil_buku['penulis']}")
                        st.write("**Deskripsi:**")
                        st.caption(hasil_buku["deskripsi"])
                else:
                    st.warning("Buku tidak ditemukan. Coba kata kunci lain.")
        else:
            st.error("Mohon masukkan judul atau penulis buku.")