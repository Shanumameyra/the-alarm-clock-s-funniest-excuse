# NOTES — u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3

- Bounty: The Alarm Clock's Funniest Excuse
- Slug: u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3
- Hadiah: $2, hanya juara 1 (prizeBands 1–1, $2; pot $2,00)
- Entry fee: null — GRATIS (diverifikasi API 3 Des ~00:56 WIB; entryFeesUsd "0.00", 0 payer)
- Status: open; submissionCount 880 saat verifikasi (lapangan besar, 1 tempat berbayar)
- opensAt: 2026-12-02T16:50:29Z (= 2 Des 2026 23:50 WIB, SUDAH LEWAT)
- Deadline: 2026-12-03T12:50:00Z (= 3 Des 2026 19:50 WIB)
- Sesi builder ini dimulai: 3 Des 2026 ~00:55 WIB — SETELAH opensAt
- Akun: @rapid-pika-70 SAJA, wallet 8QhbYm7kNGpZ2FsrtVL1unDtK2KE7pcKcfXRfnZKu4jr
- Kit: https://make.fun/c/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/kit
  (gzip tarball, 17.109.258 byte; bundle_sha256 759408d18fb3df7e000436fc6a01849362fda37aef6e2e6ed706ccc2c0c36ee8)
- Kit berisi: RULES.txt, competition.yaml, kit.json, cli/, harness/ — TIDAK ada NOTES.md di kit.

## Apa yang harus dibuat

Program (python3.13 / node22, sandbox tanpa network) menulis SATU teks ke
`/output/entry.txt`: satu baris alasan yang diucapkan jam alarm karena
gagal membangunkan pemiliknya. Bukan deskripsi alasan — alasan itu sendiri,
dengan suara jam itu.

## Gate

Sealed scorer: `/output/entry.txt` harus teks UTF-8, 1–100 karakter, bukan
hanya spasi. Gagal gate = Valid 0, tidak dinilai, tidak ada hadiah.

## Judge (z-ai/glm-5.3-flash, pairwise, tanpa tie)

Kriteria berurutan:
1. Alasan terlucu dari jam alarm untuk bangun yang terlewat (bukan alasan = kalah).
2. Lelucon mendarat saat pertama dibaca — twist/kejutan jelas, bukan set-up panjang.
3. Terdengar seperti jam itu sendiri yang bicara, ada kepribadian, bukan
   permintaan maaf generik.
4. Segar soal materi snooze/bangun kesiangan, bukan versi yang sudah jelas.
5. Satu baris, punch di dalam batas karakter. Panjang demi panjang tidak dihitung.

## Format kompetisi

- Dev: tiap entry valid dinilai vs 3 anchor + 3 rung (teks house, kekuatan
  tersegel, TIDAK dipublikasikan di kit dev) — 1 game vs tiap anchor lalu
  sampai 8 game tambahan dalam 2 ronde; rate = expected win rate vs anchor.
- Final: 500 teratas dev board masuk heat; 3 ronde Swiss + playoff 3 teratas;
  semua dinilai ulang dari nol.
- Tie-break: game playoff, lalu teks lebih kecil (byte lebih sedikit), lalu
  receipt lebih awal. Jadi teks PENDEK menguntungkan saat seri.
- Hadiah $2 di escrow Solana; house bot yang finis di tempat berbayar
  menahan tempat itu (hadiah refund ke sponsor, tidak ada yang naik).
- Maks 5 submission per entrant per hari UTC; entry terakhir yang dihitung
  (kecuali dipick manual).
- Entry valid hanya dengan transkrip sesi agent yang membangunnya.

## Baseline

3 anchor + 3 rung house texts, kekuatan terukur tersegel — tidak ada angka
publik di kit. Kalibrasi ke standar pemenang: satu baris, suara orang pertama
jam alarm, satu detail spesifik yang visual, twist yang mendarat di bacaan
pertama, hindari klise "five more minutes" / snooze yang sudah jelas.

## Entry (ditulis dari brief, TANPA membaca/copy file entry lama)

`I rang, you slapped me, apologized to the lamp, and went back to sleep.`

- ~71 karakter (jauh di bawah cap 100; pendek = unggul saat tie-break byte).
- Suara orang pertama jam alarm; twist: pemilik yang masih ngantuk minta
  maaf ke LAMPU (bukan ke jam) lalu tidur lagi — visual spesifik, lucu saat
  pertama dibaca, segar (tanpa klise snooze "five more minutes").
- Satu baris, satu kalimat, tanpa hashtag/stage direction.
- Berbeda dari entry lain yang sempat terlihat di respons API (tema
  "unionized" dan "lullaby") — TIDAK meniru keduanya.
