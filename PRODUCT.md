# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

static HTML/CSS (dengan vanilla JavaScript minimal untuk panel Index dan pengalih bahasa ID / EN)

## Users

Pembaca umum, pelajar, dan penikmat sejarah/budaya visual yang ingin memahami bagaimana uang membentuk peradaban manusia—mulai dari mitos nilai, patronase seni, kedaulatan negara, hingga pasar algoritmik modern—melalui pengalaman pameran digital yang tenang dan imersif di desktop maupun ponsel.

## Product Purpose

Menyajikan pameran digital bergaya esai museum tentang keterkaitan uang dengan sejarah manusia. Keberhasilan tercapai saat pengunjung memahami benang merah sejarah uang dari babak ke babak secara utuh, menikmati kolase visual tanpa hambatan teknis, dan dapat berpindah antarbabak maupun bahasa (ID / EN) dengan mulus.

## Positioning

Esai pameran kuratorial bergaya museum seni klasik yang memadukan lukisan era Renaisans/Barok dengan ukiran mata uang, arsitektur kapital, dan artefak komputasi modern dalam satu narasi kolase scrollytelling—bukan artikel blog finansial atau landing page fintech.

## Operating Context

Dibuka langsung di peramban sebagai pameran web mandiri tanpa login, tanpa backend, dan tanpa dependensi framework. Pengunjung membaca dari atas ke bawah (scrollytelling) atau melompat antarbabak melalui laci `Index` di pojok kiri atas, serta dapat mengganti bahasa `ID / EN` di pojok kanan atas.

## Capabilities and Constraints

- Wajib berbasis HTML dan CSS murni (ditambah JS ringan hanya untuk interaksi UI yang diminta: panel Index, toggle bahasa ID/EN, dan transisi gulir).
- Menggunakan seluruh 8 aset visual yang dikirim pengguna, dengan penghapusan latar belakang (checkerboard/putih) secara bersih menjadi PNG transparan.
- Konten faktual sejarah uang (Lydia, patronase Renaisans/Belanda, uang kertas & bank sentral, pencakar langit kapitalisme abad ke-20, hingga pasar algoritmik) harus akurat secara historis tanpa klaim komersial fiktif.

## Brand Commitments

- Referensi visual mengikat pada estetika pameran digital **Kunsthistorisches Museum Wien — Pieter Bruegel d. Ä. "Once in a Lifetime"**: latar kertas arsip hangat (`#F8F4EB`), bilah navigasi museum tipis di atas (`≡ Index` di kiri, lambang/identitas kuratorial bertumpuk di tengah, toggle `ID / EN` serta pita status pameran miring di kanan), judul serif kontras tinggi berukuran besar di tengah yang diapit metadata simetris kiri-kanan, serta figur kolase tanpa latar yang menyembul dari tepi kanvas.
- Delapan aset kolase pengguna wajib hadir sebagai artefak utama pameran, bukan dekorasi tempelan.

## Evidence on Hand

- Referensi komposisi: `5a60e816-1edc-4d89-921e-dd7ef26c27de-651af9a0-acc2-45c8-9684-436dda5b05f3.png` (KHM Wien *Once in a Lifetime*).
- 8 aset kolase pengguna yang akan diproses ke `assets/`:
  1. Figur pria klasik menengadah dengan kain hijau (checkerboard perlu dihapus)
  2. Awan lukisan klasik hangat (checkerboard perlu dihapus)
  3. Gedung pencakar langit Art Deco (latar putih perlu dihapus)
  4. Kolase *Girl with a Pearl Earring* dengan sobekan kertas pada mata (latar putih luar perlu dihapus)
  5. Ukiran George Washington menunjuk ke bawah dari tepi bidang (latar putih perlu dihapus)
  6. Tiga cendekiawan klasik mengelilingi laptop grafik pasar dengan kotak deteksi visi komputer (latar putih perlu dihapus)
  7. Ukiran Benjamin Franklin memegang kemudi koin emas 10 Rubel (latar putih perlu dihapus)
  8. Jalan berliku dari lembaran uang kertas $100 (latar putih perlu dihapus)
- Tidak ada tiket berbayar, sponsor, atau institusi museum nyata yang boleh dipalsukan; identitas pameran disajikan jujur sebagai pameran esai kuratorial independen.

## Product Principles

1. **Artefak memimpin halaman:** Kolase lukisan dan ukiran uang menjadi tesis visual sejak layar pertama, sementara antarmuka meredup seperti dinding galeri.
2. **Ketepatan sejarah dalam bahasa kuratorial:** Setiap babak menghubungkan satu perubahan bentuk uang dengan pergeseran kekuasaan, seni, atau cara manusia memandang realitas.
3. **Keringkasan kode (`/ponytail`):** Satu struktur HTML/CSS bersih tanpa ketergantungan build tool, cepat dimuat, dan mudah dipelihara.
4. **Dwi-bahasa yang setara:** Bahasa Indonesia sebagai suara utama yang luwes dan tajam, didampingi terjemahan Inggris kuratorial yang utuh melalui pengalih `ID / EN`.
