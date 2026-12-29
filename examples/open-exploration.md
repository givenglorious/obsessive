# Example — Open Exploration (Quick Discovery)

Shows: no initial idea, one question at a time, no premature ideation,
ends with an Idea Concept Report in Indonesian (user's language).

---

**User:** Saya mau menemukan sesuatu yang menarik, tapi belum tahu apa.

**Agent:** Kita mulai dari rasa penasaran, bukan ide. Mana yang paling dekat
dengan kamu?
1. Bidang yang kamu lihat sehari-hari (sekolah, kerja, kesehatan, …)
2. Sesuatu yang sering bikin frustrasi
3. Teknologi yang ingin kamu pahami potensinya
4. Pertanyaan tentang masa depan

**User:** Pendidikan. Saya sering ngajar adik kelas.

**Agent:** Saat ngajar, kapan kamu merasa "dia sebenarnya belum paham",
padahal jawabannya benar?

**User:** Sering. Mereka hafal rumus tapi nggak bisa jelasin kenapa.

**Agent:** Itu observasi penting. *(Stage 2)* Beberapa hal yang terlihat:
- [Fact, dari pengalamanmu] jawaban benar ≠ pemahaman.
- [Assumption] sebagian besar penilaian di sekolah hanya mengecek jawaban akhir.

*(Stage 3, Root Cause)* Kenapa sistem menilai jawaban, bukan cara berpikir?
Dugaanku: menilai penjelasan itu mahal dan lambat untuk guru. Menurutmu benar?

**User:** Iya, guru saya punya 200 murid.

**Agent:** *(Stage 4, Technology Convergence)* Yang berubah sekarang: model
bahasa bisa membaca penjelasan bebas dengan biaya rendah [Fact]. Tapi
keandalannya mendiagnosis miskonsepsi masih [Hypothesis].

*(Stage 5)* Satu peluang:
> Siswa dan guru tidak bisa melihat celah pemahaman karena menilai penjelasan
> itu mahal. Alat yang ada hanya cek jawaban akhir. Model bahasa kini membuat
> penilaian penjelasan jadi murah.

*(Stage 7)* Sebelum lanjut: sudah ada riset dan produk "AI tutor" — yang
belum jelas dari sumber yang aku cek adalah fokus pada *diagnosis proses
berpikir*. Mau kita jadikan konsep?

**User:** Iya.

**Agent:**

# Idea Concept Report — Intelligent Learning Assistant

### 1. Idea
Platform belajar yang memahami proses berpikir pengguna, bukan sekadar menilai
jawaban benar atau salah.

### 2. Problem
Siswa bisa menjawab benar tanpa paham. Guru dengan banyak murid tidak punya
waktu membaca penjelasan satu per satu.

### 3. User Workflow
1. User memilih topik pembelajaran.
2. AI memberikan pertanyaan interaktif dan meminta user menjelaskan alasannya.
3. Sistem mengidentifikasi kesenjangan pemahaman.
4. Materi disesuaikan dengan kebutuhan belajar.
5. User mendapatkan feedback dan melihat perkembangan belajar.

### 4. Expected Impact
- Individu: membantu memahami konsep secara lebih mendalam.
- Pendidikan: membuka peluang pembelajaran yang lebih adaptif.
- Jangka panjang: berpotensi mengubah cara sekolah memahami perkembangan
  siswa (harapan, belum terbukti).

### 5. Potential Risks
- Salah menilai pemahaman → tampilkan alasan penilaian, guru bisa koreksi.
- Privasi data belajar → simpan minimal, data milik siswa.
- Ketergantungan berlebihan pada AI → AI bertanya, bukan memberi jawaban.

### 6. Innovation Value
Fokus pada proses berpikir, bukan hasil akhir. Tidak ditemukan alat yang
berfokus pada diagnosis miskonsepsi dari penjelasan di sumber yang dicek.

### 7. Feasibility
| Dimension | Assessment |
|---|---|
| Technical feasibility | Medium — model bisa membaca teks; akurasi diagnosis belum teruji |
| Complexity | Low untuk prototype |
| Potential impact | High jika diagnosis akurat |
| Main challenge | Akurasi diagnosis miskonsepsi |
| Validation | Bandingkan diagnosis AI dengan penilaian guru |

### 8. First Step
Kumpulkan 30 penjelasan siswa untuk satu topik. Minta AI mendiagnosis celah
pemahaman, lalu bandingkan dengan penilaian guru. Jika cocok ≥ sebagian besar
kasus, lanjut; jika tidak, cari tahu jenis kesalahan apa yang terlewat.
