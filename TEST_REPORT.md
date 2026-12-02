# TEST REPORT — Drama Queen Houseplant (tester independen)

- Bounty: `u-adzinsyariif-drama-queen-houseplant-8e43dba3` — "Drama Queen Houseplant", $2 winner-take-all
- Entry teruji (F, 137 karakter, 1 baris): "I have scheduled my own funeral for Thursday. The spider plant is catering. You are not invited. You never came when I was alive, either."
- Diuji: 3 Des 2026 ~03:15–03:20 WIB (sebelum R1 06:14 WIB)
- Ruang lingkup: baca `main.py`, `BUILD_REPORT.md`, `CANDIDATES.md`; jalankan `main.py`; tulis file ini saja. `main.py` dan file repo lain TIDAK diubah. Tidak ada submission.

## 1. Verifikasi teknis — LULUS (semua)

| Pemeriksaan | Hasil |
|---|---|
| `python3 main.py` 2× | Output byte-identik, sha256 `ffe4a326c2a7a2bbb92465a853ea66e254e2f5bac20d1a7c589ece1b8bff4005` (cocok dengan BUILD_REPORT §6) |
| `/output/entry.txt` panjang | 137 karakter UTF-8 / 137 byte — dalam gate 1–140 |
| Baris | 1 baris, tanpa newline di akhir (0 karakter `\n`) |
| Mode file | 0644 |
| `main.py` import | Hanya `os` (stdlib) |
| Network / clock / random / env | Tidak ada di kode. Satu-satunya hit grep (`random`, `clock`, dsb.) adalah kata di docstring "no network/clock/random/env" — bukan pemakaian |
| Deterministik | Ya — string konstan, tanpa input variabel |

## 2. Penilaian isi vs 5 kriteria juri (berurutan, dari BUILD_REPORT §2)

### k1 — Keluhan satu baris houseplant yang belum disiram, pengabaian jelas — GAGAL (lemah)
Alasan: pengabaian tersirat lewat pemakaman dan "You never came when I was alive, either.", tetapi baris TIDAK PERNAH menyebut air, haus, atau hari tanpa siraman — premis "belum disiram" hanya bisa disimpulkan, bukan dinyatakan.
Kutipan relevan: "You never came when I was alive, either."

### k2 — Taruhan naik (pengkhianatan/doom/martabat/tuduhan terbuka) — LULUS
Alasan: doom konkret (pemakaman sendiri yang dijadwalkan) ditutup tuduhan terbuka yang membingkai ulang seluruh baris sebagai dakwaan.
Kutipan relevan: "I have scheduled my own funeral for Thursday." + "You never came when I was alive, either."

### k3 — Tawa nyata (deadpan/presisi absurd/twist akhir) — LULUS
Alasan: deadpan dipertahankan sepanjang baris, presisi absurd ("for Thursday", "is catering") lalu twist akhir mengubah lelucon pemakaman menjadi tuduhan.
Kutipan relevan: "The spider plant is catering."

### k4 — Satu suara/karakter konsisten — LULUS
Alasan: satu suara tanaman dari awal sampai akhir; spider plant hanya disebut, bukan ikut bicara.
Kutipan relevan: "I have scheduled my own funeral for Thursday."

### k5 — Sudut segar, jelas sekilas — LULUS
Alasan: pemakaman tanaman + katering oleh tanaman lain adalah sudut yang belum umum, dan premisnya langsung jelas dari kalimat pertama.
Kutipan relevan: "I have scheduled my own funeral for Thursday. The spider plant is catering."

## 3. Perbandingan vs runner-up A dan H

- **A** (131 karakter): k1 PALING KUAT ("I have had no water in eleven days and no name in four years") + pengkhianatan spesifik ("You named the new fern on Tuesday"); tetapi k2 lebih lemah (menghantui < pemakaman + tuduhan) dan twist akhirnya ("I am now haunting this windowsill") kurang menggigit dibanding kalimat terakhir F.
- **H** (131 karakter): k1 kuat ("Eleven days") dan k3 kuat ("I have started drinking my own dust out of spite" — visual lucu dan spesifik); tetapi k2 PALING LEMAH — "I get a glance" hanya keluhan ringan, tanpa doom/pengkhianatan/tuduhan setara F atau A.
- **Kesimpulan:** F memang yang terkuat di k2 dan k3, dan terkuat secara keseluruhan — TETAPI hanya bila k1 tidak menjadi penentu. Karena k1 adalah kriteria PERTAMA yang memutuskan ("kriteria pertama yang berbeda memutuskan"), keunggulan eksplisit A/H di k1 adalah risiko duel yang nyata, bukan selera. Bukti dari dalam proses sendiri: round-robin sim-judge mencatat A memenangkan satu panggilan atas F justru di k1 (call2 A +2 k1). Lawan mana pun yang menyatakan "no water / eleven days" secara eksplisit dapat mengalahkan F di k1 sebelum k2/k3 sempat dihitung.

## 4. Cacat konkret + perbaikan

**Cacat (1, konkret — bukan selera):** F tidak menyatakan premis "belum disiram" di dalam baris. Kematian tanaman bisa dibaca sebagai sebab apa pun; juri yang menerapkan k1 secara ketat dapat menilai pengabaian F kalah jelas dari entry yang menulis "no water / eleven days" secara eksplisit.

**Perbaikan konkret — satu baris alternatif (130 karakter, 1 baris, terverifikasi lewat `python3 -c`):**

> "Eleven days, no water. I scheduled my funeral for Thursday. The spider plant is catering. You never came when I was alive, either."

Yang dipertahankan: premis eksplisit k1 ("Eleven days, no water."), doom + "Thursday", katering spider plant (k3), dan kalimat tuduhan akhir (k2/k3 — beat terkuat F). Yang dibuang: "You are not invited." (beat tengah yang paling lemah — redundan dengan tuduhan akhir) serta kata "have"/"own" (penghematan karakter tanpa mengubah makna). Baris ini BUKAN salinan entry lain dan bukan baris "You watered the plastic plant..." dari bounty Houseplant's Complaint.

Catatan: perbaikan ini perlu satu putaran sim-judge ulang (F-baru vs A, dan F-baru vs F-lama) sebelum submit, karena penghapusan "You are not invited." mengubah ritme baris — tetapi strukturnya identik dengan F yang sudah menang round-robin, jadi risikonya kecil.

## 5. Verdict akhir — PERLU PERBAIKAN

- Teknis: LULUS penuh (byte-identik, 137 karakter, 1 baris, 0644, stdlib saja, deterministik).
- Isi: 4 dari 5 kriteria LULUS (k2–k5 kuat); **k1 GAGAL-lemah** — satu cacat konkret: premis "belum disiram" tidak dinyatakan.
- Daftar cacat: (1) tidak ada kata air/haus/hari tanpa siraman di dalam baris F.
- Langkah berikut: ganti ENTRY di `main.py` ke baris alternatif §4 (130 karakter), jalankan ulang verifikasi teknis, sim-judge sekali (F-baru vs A), lalu submit sebelum R1 06:14 WIB. Waktu masih cukup (~3 jam dari penulisan laporan ini).
