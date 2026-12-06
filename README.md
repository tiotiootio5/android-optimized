# Android Optimized (AO)

Modpack optimasi performa Minecraft Java Edition (Fabric) untuk launcher Android (**Zalith Launcher**, **Fold Craft Launcher / FCL**, **PojavLauncher**), terinspirasi dari **Fabulously Optimized**.

## Fitur Utama
- **Fokus Performa Mobile**: Menggunakan Sodium, Lithium, FerriteCore, EntityCulling, MoreCulling, ImmediatelyFast, dan ModernFix dengan konfigurasi ringan agar aman untuk RAM dan suhu HP.
- **Ramah Layar Sentuh**: Pre-configured dengan MidnightControls (`TOUCHSCREEN`), skala GUI nyaman untuk HP, dan pengaturan grafis default yang seimbang.
- **Mod Menu Helper**: Resource pack bawaan dengan 8 bahasa untuk deskripsi dan marker konfigurasi mod di Mod Menu.
- **Berbasis Packwiz**: Mudah di-export menjadi `.mrpack` dan siap untuk rilis multi-platform.

## Cara Install di Android
1. Download file `.mrpack` terbaru dari halaman **Releases**.
2. Buka launcher Android kamu (**Zalith Launcher**, **FCL**, atau **PojavLauncher**).
3. Pilih **Import Modpack / Install .mrpack** dan pilih file yang sudah di-download.
4. Jalankan game! *(Disarankan menggunakan renderer **MobileGlues** atau **Zink** jika ingin mencoba shader).*

## Status Mod yang Sedang Diuji
Beberapa mod bawaan FO masih dalam tahap pengujian kompatibilitas di launcher Android:
- **Iris Shaders** — perlu diuji di renderer **MobileGlues / Zink** vs **GL4ES**.
- **Fabrishot** — perlu diuji batas penggunaan RAM saat screenshot resolusi tinggi.
- **FastQuit** — perlu diuji kestabilannya di storage I/O Android.

## Struktur Repositori
- `Packwiz/` — Source utama modpack per versi Minecraft.
- `Resource Packs/Mod Menu Helper/` — Source terjemahan Mod Menu Helper (8 bahasa).
- `scripts/` — Script verifikasi konfigurasi dan bahasa (`verify_configs.py`, `verify_lang.py`).
- `.github/workflows/release.yml` — Build `.mrpack` otomatis ke GitHub Releases.