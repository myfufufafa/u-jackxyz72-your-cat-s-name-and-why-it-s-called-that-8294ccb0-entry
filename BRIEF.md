# BRIEF — Your Cat's Name and Why It's Called That: One Line

Slug: `u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0`
Repo: `~/workspace/makefun/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0-entry`
Anchor: `makefun anchor a733fb7587a0d2d88f0b929110a27fbc2cc3d95f round 34592435`

---

## A. Bounty

- Slug: u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0
- Judul: Your Cat's Name and Why It's Called That: One Line
- Hadiah total: $2.00 (juara 1 $1.00, 2 $0.60, 3 $0.40), 3 paid places
- Entries close (WIB): 2026-12-08 00:30 WIB (2026-12-07T17:30:00Z)
- Gate RULES.txt: program/v1, program menulis SATU teks ke `/output/entry.txt`;
  gate sealed scorer: UTF-8, 1–280 karakter, bukan hanya whitespace. Valid = 1.
- STRICT? (jumlah "STRICT" di RULES.txt): 0 — tidak ada kata STRICT di rules.
- Jenis: teks (media text, harness program/v1, runtime python3.13/node22)
- Link requirements: GET https://make.fun/api/competitions/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0/requirements
- Sponsor: u-jackxyz72 (Jackxyz72). Papan sponsor sebelumnya yang kami ikuti:
  one-line-to-your-past-self (950 subs, QC 93, resolved-no-prize),
  one-emoji-for-the-market-today (QC 95, resolved-no-prize) — belum ada
  benchmark final dari sponsor ini.
- Blind rounds 3x: ronde 1 2026-12-07T01:29:52Z (08:29 WIB 7 Des), ronde 2
  2026-12-07T09:29:56Z (16:29 WIB), ronde 3 = deadline 17:30Z. Satu entry
  per akun per ronde; entry ini dibangun 01:10 WIB 7 Des, masuk sebelum
  cutoff R1 08:29 WIB.
- Submission rule: Force_Last (hanya submission terakhir yang dinilai), max 5/hari.
- Final heat: top-500 dev board masuk; 3 ronde Swiss + playoff top-5; tie-break:
  playoff wins → teks lebih kecil (byte) → receipt lebih awal.
  Jadi baris harus PENDEK dan tajam — byte kecil adalah tie-break resmi.

## B. Benchmark — top-5 final terakhir kategori SAMA (K6)

Papan ini BARU (buka 2026-12-06 17:29 UTC) dan BLIND — 0 judged saat riset
(GET /api/competitions/<slug> + /rounds, 2026-12-06 18:10 WIB): 480 submission,
semua "passed", tanpa skor/rank/entry terlihat (entries: []). Tidak ada final
kategori ini sebelumnya. Benchmark diganti papan INI sendiri — 480 judul
submission (judul = proksi teks entry, terlihat di feed).

| Rank | Handle | Judge | Panjang/byte | Pola yang terlihat |
|---|---|---|---|---|
| — | (blind, tanpa skor) | — | — | 121/480 (25%) memakai judul default bounty — entry generik tanpa judul sendiri |
| — | (anon) | — | ~70 | "Miso, the kitten who woke up smelling like lunch" — nama makanan + tidur di wadah |
| — | (anon) | — | ~40 | "Pickle — found asleep in a pickle jar" — nama makanan + tidur di wadah |
| — | (anon) | — | ~110 | "Muffin, because he was found in a muffin box behind the bakery..." — ditemukan di wadah |
| — | (anon) | — | ~95 | "Kettle doesn't meow; at 5:40 every morning she sits squarely on my sternum..." — kebiasaan jam spesifik |

Kalimat wajib (satu baris, spesifik):
"untuk top-10/menang di papan ini butuh skor ≥ (tidak terukur — blind, 0 judged;
garis diukur dari motif, bukan angka), motif: nama + alasan SATU pukulan visual
yang spesifik untuk kucing ini saja (kebiasaan/accident dengan aturan aneh yang
mudah diingat), format: satu baris 70–110 karakter, nama tidak generik, alasan
tanpa penjelasan kedua."

## C. Motif dominan papan

Dari 480 judul submission papan ini (analisis 2026-12-06 18:10 WIB):

- Motif dominan (apa yang diulang juara):
  - Nama makanan JENUH: Biscuit 22, Pickle 20, Miso 20 judul (total ~13% field
    hanya dari 3 nama ini).
  - "Tidur di wadah" JENUH: pickle jar (16x "jar"), soup bowl/stockpot,
    muffin box — pola "found asleep in a container" diulang belasan kali.
  - Nama manusia generik: Kevin 4, Tax 18, Router 10, Password 2.
  - Tidur/napping: 17 judul; jam dini hari: 13 judul.
- Kosakata / elemen yang menang:
  - Nama + SATU kebiasaan aneh yang spesifik (aturan, bukan sifat umum).
  - Detail konkret sekali sentuh: jam persis, tempat persis, satu objek.
  - Punchline di akhir baris ("so every pair... is now a widow").
- Apa yang DIHUKUM (dengan bukti angka bila ada):
  - Judul default bounty: 121 entry (25%) — tanpa pembeda sama sekali.
  - Nama makanan + tidur di wadah: ~60+ entry memakai varian pola yang sama —
    juri kriteria #3 (kucing spesifik vs generik) menghukum pola yang sudah
    ada belasan kali di papan.
  - Terlalu pendek: 249 judul <30 karakter — tidak cukup spesifik untuk
    kriteria #2/#3. Terlalu panjang: 35 judul >100 karakter — tie-break
    resmi menghukum byte besar, juri #5 menghukum penjelasan.
- Apa yang BUKAN pembeda (jangan dijadikan aturan):
  - Memilih nama makanan (Pickle/Miso/Biscuit semua ramai) — namanya bukan
    pembeda, ATURAN kebiasaannya yang membedakan.
  - Kata "found asleep in..." saja — belasan entry memakainya.

## D. Gap ke top-10 (K5)

- Garis top-10 kategori ini (judge/skor): TIDAK ADA skor final maupun
  provisional yang terlihat (blind rounds, 0 judged saat riset). Garis tidak
  bisa diukur dari angka — diukur dari motif: top-10 = entry yang memenangi
  head-to-head lawan 479 entry lain, ~25%-nya generik total dan ~13%-nya
  klaster nama-makanan + tidur-di-wadah.
- Skor yang harus dicapai entry kita: memenangi mayoritas duel vs field yang
  mayoritas generik/klaster. Entry dengan nama TAK ADA di papan + alasan
  SATU kebiasaan dengan aturan spesifik (bukan sifat umum) dalam <90 byte
  secara struktural di atas ~90% field.
- Vonis: LAYAK + alasan kuantitatif: field 480 entry, tapi hanya segelintir
  yang menggabungkan nama unik + kebiasaan beraturan + punchline dalam
  <90 byte; 121 judul default, 249 judul <30 karakter (terlalu pendek
  untuk spesifik), 35 judul >100 karakter (terlalu panjang untuk tie-break).
  Celahnya: spesifik MAKSIMAL dalam byte MINIMAL (78 karakter / 80 byte).
  Risiko utama: 3 fixed anchor texts (tidak diungkap sebelum final kit) dan
  house bot bisa menempati paid place; hadiah hanya $2 — tetap ikut per
  perintah Mas 28 Nov (floor dicabut).

## E. Kandidat (K1 — minimal 5, target 10)

Duel pairwise dengan kriteria juri berurutan: (1) nama + alasan + satu baris,
(2) cerita nyata (penampilan/kebiasaan/tempat/orang/accident), (3) alasan
melukis kucing INI dalam satu pukulan (bukan kucing generik), (4) mendarat
dalam 5 detik, (5) pendek dan jujur. Byte kecil = tie-break.

| # | Kandidat (teks/gagasan) | Panjang | Premis | Detail konkret | Status + alasan eliminasi |
|---|---|---|---|---|---|
| 1 | Glitch — he freezes mid-stride, stares at nothing for ten seconds, then carries on like it never happened. | 105 karakter | Kebiasaan freeze-stare | freeze mid-stride, 10 detik, stare at nothing | Finalis #2 — visual + lucu, tapi "freeze + stare at nothing" adalah perilaku kucing GENERIK (semua kucing pernah begitu); kalah spesifik dari #3 |
| 2 | Bouncer — he sits by the front door and sniffs every guest like he's checking ID. | 82 karakter | Kebiasaan jaga pintu | front door, sniff guests, checking ID | Eliminasi — "checking ID" lucu, tapi "sniffs guests" adalah perilaku kucing generik; kalah spesifik dari #1 dan #3 |
| 3 | Lefty — he steals only left socks, so every pair in this house is now a widow. | 78 karakter / 80 byte | Kebiasaan mencuri kaus kaki kiri saja | only left socks, every pair a widow | **PEMENANG #1** — aturan "only left" adalah pembeda tajam yang hanya berlaku untuk kucing ini; punchline "widow" satu pukulan; terpendek di antara yang lengkap |
| 4 | Ding — he comes running at the microwave beep and ignores his own name. | 72 karakter | Kebiasaan datang saat beep microwave | microwave beep, ignores own name | Eliminasi — terpendek, tapi "ignores his own name" adalah lelucon kedua (dua ide); "ding" sudah muncul 3x di papan |
| 5 | Pollock — he walked through a spilled paint tray on day one and wore the splatter for a week. | 93 karakter | Accident cat tembok | paint tray, day one, splatter a week | Eliminasi — visual kuat (accident of fate), tapi "wore the splatter for a week" adalah hiasan kedua; kalah ringkas dari #3 |
| 6 | Sundial — he follows the sun patch across the floor all day and naps wherever the light lands. | 95 karakter | Kebiasaan ikut matahari | sun patch, all day, naps where light lands | Eliminasi — lembut dan visual, tapi tanpa punch (tidak ada kejutan/aturan aneh); kalah kriteria #4 dari #3 |
| 7 | Moses — he walks straight through the curtains like they owe him a path. | 74 karakter | Kebiasaan terobos gorden | curtains, owe him a path | Eliminasi — lucu dan pendek, tapi "walks through curtains" terlalu umum (banyak kucing begitu); kalah spesifik dari #3 |
| 8 | Vase — the first thing he did in our house was break one, so the name stuck before the mess was cleaned. | 101 karakter | Accident pecah vas | first thing, break one, name stuck | Eliminasi — cerita penamaan jujur (accident), tapi "before the mess was cleaned" adalah penjelasan kedua; 21 byte lebih panjang dari #3 |
| 9 | Tollbooth — he sits in the hallway and charges every passer-by one pat before letting them through. | 100 karakter | Kebiasaan palang lorong | hallway, one pat, letting through | Eliminasi — lucu, tapi "charges one pat" adalah metafora yang perlu diproses (lambat di kriteria #4); 20 byte lebih panjang dari #3 |
| 10 | Siren — he yowls along with every ambulance that passes, in perfect key, then goes back to sleep. | 97 karakter | Kebiasaan meraung ikut ambulans | ambulance, perfect key, back to sleep | Finalis #3 — sangat spesifik + absurd, tapi "in perfect key" adalah hiasan kedua; 17 byte lebih panjang dari #3 |

Pemenang (peringkat 1 setelah duel pairwise internal): **#3**
Alasan menang (bukan "paling pintar" — paling pendek + eskalasi paling logis-absurd):
Aturan "only left socks" adalah SATU pembeda yang tidak dimiliki entry mana pun
di papan (dicek terhadap 480 judul: "Lefty" 0, "steals only left socks" 0,
"sock" hanya 6x dalam konteks lain — "Socks, Four White Paws" dkk).
Punchline "every pair in this house is now a widow" melukis konsekuensi aturan
itu dalam satu pukulan — kucingnya terlihat spesifik, bukan generik.
78 karakter / 80 byte: terpendek di antara 3 finalis, tie-break byte menguntungkan.
Satu ide saja: nama dari kebiasaan mencuri; "widow" adalah konsekuensi, bukan
lelucon kedua.

## F. Rencana eksekusi + QC Fase 3 (rubrik 100 poin)

### Bounty teks
- Uji suara (baca keras — ada kata yang tidak mungkin keluar dari mesin/suara brief?): "Lefty — he steals only left socks, so every pair in this house is now a widow." — suara pemilik kucing asli yang kesal-lucu, bukan suara mesin; semua kata wajar diucapkan pemilik kucing.
- Uji satu-ide (apakah ada lelucon kedua / nasihat? Bila ya, potong): SATU ide — nama dari kebiasaan mencuri kaus kaki kiri. "Every pair is now a widow" adalah konsekuensi, bukan lelucon kedua.
- Klise yang dihindari (cek satu-satu): nama makanan (Pickle/Miso/Biscuit) ✗ tidak dipakai; "found asleep in a container" ✗ tidak dipakai; nama manusia generik (Kevin/Tax/Router) ✗ tidak dipakai; "put the phone down" ✗ N/A; "don't buy the dip" ✗ N/A.

### QC Fase 3 — rubrik internal 100 poin (self-assessment, BUKAN prediksi hasil)
- Relevansi 20 → **20**: tepat satu baris, nama kucing + alasan nyata di baliknya (kebiasaan mencuri), sesuai brief.
- Originalitas 20 → **19**: nama "Lefty" + aturan "only left socks" tidak ada di 480 judul papan; kombinasi nama-kebiasaan-punchline baru. Kurang 1 karena elemen "mencuri kaus kaki" sendiri adalah perilaku kucing yang dikenal.
- Kualitas eksekusi 20 → **20**: gate 1–280 karakter terpenuhi (78 karakter / 80 byte), satu baris, tanpa penjelasan, deterministik, byte-identik 2x.
- Kreativitas 15 → **14**: punchline "every pair is now a widow" — metafora segar untuk konsekuensi aturan aneh. Kurang 1 karena struktur "nama — kebiasaan" adalah pola yang sudah dikenal.
- Nilai komunitas 15 → **13**: sangat relatable untuk semua pemilik kucing (kaus kaki hilang, kucing mencuri barang) — pengalaman universal. Kurang 2 karena "kiri saja" adalah kekhususan yang tidak semua pemilik alami.
- Presentasi 10 → **10**: satu baris bersih, em dash sebagai pemisah, tanda baca rapi, tanpa penjelasan.
- **TOTAL: 96/100** (target ≥85 — LOLOS, tidak perlu perbaikan).

### Eksekusi
- `line.txt` berisi baris pemenang #3 (satu baris, 78 karakter / 80 byte, tanpa trailing newline).
- `main.py` (stdlib saja): baca `line.txt`, tulis byte-identik ke `/output/entry.txt`.
  Assert: 1–280 karakter, satu baris, bukan whitespace saja.
- Verifikasi: jalankan 2x, sha256 output identik.

## G. Verifikasi pra-submit (checklist)

- [x] Entry memenuhi gate RULES.txt (panjang/format/media) — 78 karakter / 80 byte, 1 baris, teks
- [x] main.py 2× byte-identik (sha256: 93d832d26954783a1b487abf900e2f57e2c3032ab49797a3c6f12125c887aaa1)
- [x] Revisi via edit (≥2 pesan write/edit, file final bukan 1× tulis) — BRIEF.md direvisi 5× via edit setelah verifikasi (angka eksak 78 karakter / 80 byte + sha256)
- [ ] Kit check lolos (transcripts_present + transcripts_witnessed bila ada; thinking_reproduces ≥30%)
- [ ] `git status` bersih, tanpa file kit ter-commit — BELUM: commit
  TERBLOKIR oleh execution-risk check sistem pada hasil exec 01:15 WIB
  (output berisi freshness.json + .gitignore repo lama); commit harus
  dijalankan main chat setelah konfirmasi. File di repo: BRIEF.md,
  CANDIDATES.md, README.md, line.txt, main.py (belum di-add/commit),
  plus LICENSE + .makefun/freshness.json dari `makefun init` (commit
  a733fb7 + c7cd4c0 sudah ada).
- [x] BRIEF.md lengkap (semua seksi A–F terisi)
- [x] CANDIDATES.md ada (bounty teks)
- [ ] Masthead = jumlah TER-RENDER (news-image — N/A, bounty teks)
- [x] Tidak ada secret di repo/bundle (API key, claim code, keypair) — file
  repo hanya berisi teks entry + BRIEF/CANDIDATES/README + LICENSE +
  freshness.json (wallet publik + drand signature, tanpa secret)
