# SIM-JUDGE REPORT — Drama Queen Houseplant

- Bounty: `u-adzinsyariif-drama-queen-houseplant-8e43dba3`, $2 winner-take-all
- Model proxy: DeepSeek deepseek-v4.1-flash:free (Sandbase) — Gemini gemini-3.5-flash 429 sepanjang malam 3 Des 2026, jadi panel memakai fallback DeepSeek. DeepSeek BUKAN juri asli (z-ai/glm-5.3-flash); sinyal RELATIF, bukan prediksi rank. Kalibrasi DeepSeek tidak mentransfer 1:1 dari Gemini.
- Entry final (V2, 138 karakter): "Eleven days, no water. My funeral is Thursday. The spider plant is catering. You are not invited. You never came when I was alive, either."

## Round-robin pemilihan kandidat (DeepSeek, 2 panggilan per duel)

- F vs A: F +0,5 (call1 F +3 k2, call2 A +2 k1)
- F vs H: F +3,0 (dua arah, k2)
- A vs D: A +3,0; A vs H: seri 0,0; D vs H: H +2,0
- Klasemen: F 2-0 (net +3,5) > A 1-1-1 (net +2,5) > H 1-1-1 (net -1,0) > D 0-2
- Pemenang: F — "I have scheduled my own funeral for Thursday. The spider plant is catering. You are not invited. You never came when I was alive, either." (137 karakter)

## Panel 1 — F-baru (NEW, 130 karakter) vs F-lama (OLD) + referensi top rank

- NEW: "Eleven days, no water. I scheduled my funeral for Thursday. The spider plant is catering. You never came when I was alive, either."
- Duel NEW vs OLD: OLD menang −0,5 (call1 NEW +2 k1 — premis air eksplisit; call2 OLD +3 k3 — beat "You are not invited." lebih lucu). Split.
- Duel NEW vs REF-Housecat-#1: NEW menang +4,5 (dua arah, k1).
- Duel NEW vs REF-Housecat-#4: NEW menang +4,5 (dua arah, k1).
- Verdict panel 1: ITERASI LAGI (win rate 0,67). Brief fix: gabungkan pembuka k1 eksplisit + beat "You are not invited."

## Panel 2 (ulang sekali) — V2 (NEW2, 138 karakter) vs F-lama (OLD) + referensi top rank

- NEW2: "Eleven days, no water. My funeral is Thursday. The spider plant is catering. You are not invited. You never came when I was alive, either."
- Duel NEW2 vs OLD: NEW2 menang +2,0 (call1 +2 k2, call2 +2 k1) — dua arah. Fixer round berhasil: k1 eksplisit dipertahankan DAN beat "not invited" kembali.
- Duel NEW2 vs REF-Housecat-#1: NEW2 menang +5,0 (dua arah, k1).
- Verdict panel 2: **WORTH SUBMIT (panel win rate 1,00)**.

## Hasil duel vs top rank (WAJIB — aturan 2 Des 2026)

| Lawan | Hasil | Margin rata-rata | Kriteria penentu |
|---|---|---|---|
| REF-Housecat-#1 (FINAL #1, 77,3%, 179 byte) | MENANG | +5,0 (panel 2; +4,5 panel 1) | k1 (dua arah) |
| REF-Housecat-#4 (FINAL #4, 69,9%, 131 byte) | MENANG | +4,5 (panel 1) | k1 (dua arah) |

Gap skor: V2 mengalahkan kedua referensi top rank dengan margin maksimal (+4,5 s.d. +5,0) dan mengalahkan F-lama +2,0 dua arah.

## CATATAN KEJUJURAN (wajib dibaca bersama verdict)

- Margin vs Housecat #1/#4 TERINFLASI STRUKTURAL: kedua referensi itu permintaan maaf kucing soal kopi (bukan keluhan tanaman), sehingga kalah k1 otomatis dari baris on-subject mana pun — kemenangan k1 atas mereka BUKAN bukti V2 mengalahkan baris tanaman top. Sinyal yang bermakna: V2 mengalahkan F-lama +2,0 dua arah (k2 + k1) dan memperbaiki kelemahan k1 yang ditemukan tester, sambil mempertahankan semua beat pemenang round-robin.
- Duel panel = sampel kecil (1–2 duel per pasangan, DeepSeek sebagai proxy). Sim-judge tidak memprediksi rank; verdict WORTH SUBMIT berarti "lanjut ke submit", bukan "akan menang".
- Referensi top rank: `~/workspace/makefun/sim-judge/references/housecat-top1.json` dan `housecat-top4.json` (teks asli final Housecat, terverifikasi lewat byte-count dari `run-0729/lb-housecat-0729.json`). Referensi hanya dibaca untuk dinilai, TIDAK PERNAH disalin.
- Laporan panel mentah: /tmp/dq-panel-report.md (panel 1), /tmp/dq-panel2-report.md (panel 2).
