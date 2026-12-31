# Example — Open Exploration (Obsessive Voice + Forge by Turn 2)

Shows: zero fluff, ≤60-word Turn 1 with direct GitHub access option, no leaked
stage labels, 2 concrete visionary Idea Cards forged on Turn 2, crisp 1-screen
Idea Concept Report on Turn 3.

---

**User:** Saya mau bikin proyek AI yang visioner, tapi belum punya ide.

**Agent:** Kita cari ide yang layak dibela — bukan daftar generik. Mulai dari mana?
1. **Akses GitHub / folder proyekmu** — bedah repo lama (read-only) cari peluang baru.
2. **Satu gesekan nyata** — masalah yang bikin kamu atau orang sekitar kesal.
3. **Gelombang teknologi** — hal yang hari ini terasa seperti "mainan" tapi besar 5–10 tahun lagi.
4. **Bidang bebas** — sebut satu topik yang bikin penasaran.

**User:** Pendidikan. Aku sering ngajar adik kelas — mereka hafal rumus tapi sebenarnya nggak paham.

**Agent:** Akar masalahnya jelas: **menilai alasan itu mahal, jadi sekolah cuma menilai jawaban akhir** `[Assumption]`. Dua ide visioner dari celah itu:

### 1. Misconception Mirror
- **Ide:** Asisten belajar yang membaca *penjelasan* siswa untuk mendiagnosis salah konsep di balik jawaban — bukan menilai benar/salah.
- **Celah / Keunggulan:** Menghapus budaya "koreksi skor akhir"; meminjam pola medis *diagnose before treating*.
- **Gelombang (Why now / Toy):** Biaya LLM membaca teks bebas jatuh drastis `[Fact]`; tutor AI masih dipandang "mainan PR", padahal nilai terbesarnya ada di diagnostik penalaran.
- **Utility Delta × Reach:** Lompatan besar untuk tiap guru (1 guru bisa petakan celah ratusan murid sekaligus).
- **Realitas & Risiko:** `[Hypothesis]` — salah tuduh miskonsepsi pada penjelasan singkat/bahasa tidak baku bisa merusak kepercayaan diri siswa.

### 2. Reverse Tutor
- **Ide:** Sistem di mana siswa *mengajar* AI yang sengaja berperan sebagai murid bingung — pemahaman diuji dari seberapa jelas siswa meluruskan kesalahan AI.
- **Celah / Keunggulan:** Membalik peran tutor dan menghapus ujian hafalan tertutup (bisa bikin siswa susah nyontek).
- **Gelombang (Why now / Toy):** Dialog suara/teks AI real-time makin murah `[Fact]`, sehingga "ujian lisan 1-on-1" bisa diskalakan.
- **Utility Delta × Reach:** Lebih dalam dari kuis; relevan untuk siswa SMP–kuliah dan pelatihan kerja.
- **Realitas & Risiko:** `[Speculation]` — siswa bisa bosan jika peran AI terasa dibuat-buat atau terlalu lambat menguji konsep inti.

Mana yang mau kita bedah sampai tuntas jadi **Idea Concept Report** — **#1**, **#2**, atau ada asumsi yang mau kamu bantah dulu?

**User:** #1.

**Agent:**

# Idea Concept Report — Misconception Mirror

### 1. Idea
Asisten belajar yang mendiagnosis *cara berpikir* siswa dari penjelasan bebasnya, bukan sekadar menilai jawaban benar atau salah.

### 2. Problem
Siswa bisa menjawab benar karena hafalan tanpa paham konsep. Guru dengan banyak murid tidak sempat membaca alasan tertulis satu per satu.

### 3. User Workflow
1. Siswa memilih topik dan menjawab satu soal konseptual.
2. Siswa menulis (atau mengucapkan) alasan singkat di balik jawabannya.
3. Sistem menampilkan *dugaan* celah pemahaman dan meminta konfirmasi ("Apakah ini maksudmu?").
4. Sistem memberi satu contoh pembanding agar siswa meluruskan konsepnya sendiri.
5. Siswa menjelaskan ulang; guru mendapat ringkasan anonim miskonsepsi terbanyak di kelas.

### 4. Expected Impact
- **Siswa:** Lebih sadar letak salah paham sejak dini *(diharapkan, belum terbukti)*.
- **Guru:** Tahu konsep mana yang macet tanpa mengoreksi ratusan paragraf manual *(diharapkan, belum terbukti)*.
- **Jangka panjang:** Menggeser evaluasi dari hafalan jawaban ke kejernihan penalaran *(diharapkan, belum terbukti)*.

### 5. Potential Risks
- **Salah diagnosis** → tampilkan sebagai *hipotesis*, bukan vonis; sediakan koreksi guru.
- **Bias bahasa tidak baku** → uji variasi gaya bahasa dan sediakan input suara.
- **Privasi & ketergantungan AI** → data minimal; AI bertanya balik, bukan memberi jawaban akhir.

### 6. Innovation Value
Berfokus pada *diagnostik penalaran berbasis konfirmasi*, bukan skor akhir. Dalam sumber yang dicek, banyak AI tutor menahan jawaban — belum banyak yang teruji khusus mendiagnosis miskonsepsi di konteks bahasa lokal.

### 7. Feasibility
| Dimension | Assessment |
|---|---|
| Technical feasibility | Medium — teks bisa dianalisis, tapi akurasi diagnosis belum stabil |
| Complexity | Low untuk prototipe uji |
| Potential impact | High jika diagnosis akurat |
| Main challenge | Akurasi pada penjelasan singkat/tidak baku |
| Validation | Bandingkan diagnosis AI vs label guru |

### 8. First Step
Kumpulkan 20–30 penjelasan siswa untuk satu topik rawan miskonsepsi. Bandingkan diagnosis AI dengan label 1–2 guru. **Lanjut** jika mayoritas cocok dan membantu siswa; **berhenti/pivot** jika sering salah tuduh.
