# 📚 E-book Explorer AI

Sebuah chatbot cerdas yang berfungsi sebagai pustakawan digital pribadi. Aplikasi ini membantu pengguna menemukan dan mendapatkan rekomendasi e-book berdasarkan judul, penulis, atau bahkan ide konseptual. Dibuat dengan Streamlit, Google Books API, dan ditenagai oleh Google Gemini API.

## ✨ Fitur-fitur

* **Pencarian Langsung:** Mencari buku secara spesifik berdasarkan judul atau penulis menggunakan Google Books API.
* **Tampilan Detail:** Menampilkan informasi lengkap termasuk gambar sampul, penulis, dan deskripsi buku.
* **UI Interaktif:** Dibangun dengan Streamlit untuk pengalaman pengguna yang mudah dan responsif.
* **(Segera Hadir) Rekomendasi Cerdas:** Fitur untuk meminta rekomendasi buku dari AI Gemini berdasarkan genre, topik, atau buku sejenis.

## 📸 Tampilan Aplikasi

*[Tambahkan screenshot aplikasi Anda di sini. Anda bisa drag-and-drop file gambar saat mengedit file ini.]*

## 🚀 Cara Menjalankan Proyek

Untuk menjalankan proyek ini di komputer lokal, ikuti langkah-langkah berikut:

1.  **Clone repositori ini:**
    ```bash
    git clone [https://github.com/anstronganstrong23-collab/Ebook-Explorer-AI.git](https://github.com/anstronganstrong23-collab/Ebook-Explorer-AI.git)
    cd Ebook-Explorer-AI
    ```

2.  **Buat dan aktifkan environment conda:**
    ```bash
    conda create -n ebook-env python=3.9
    conda activate ebook-env
    ```

3.  **Install semua library yang dibutuhkan:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Buat file `.env`** di dalam folder proyek dan isi dengan API Key Anda:
    ```
    GEMINI_API_KEY="API_KEY_GEMINI_ANDA"
    BOOKS_API_KEY="API_KEY_GOOGLE_BOOKS_ANDA"
    ```

5.  **Jalankan aplikasi Streamlit:**
    ```bash
    streamlit run app.py
    ```
---
