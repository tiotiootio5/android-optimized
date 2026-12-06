# Developer README — Android Optimized

Dokumentasi teknis untuk maintainer dan kontributor repositori **Android Optimized (AO)**.

## Struktur Repositori
- `Packwiz/<mc-version>/` — Source utama modpack (berbasis [Packwiz](https://packwiz.infra.link/)).
  - `mods/` — File `.pw.toml` tiap mod.
  - `config/yosbr/` — Default config AO yang diterapkan saat pertama kali install tanpa menimpa pengaturan user yang sudah ada.
  - `resourcepacks/` — Berisi `Mod Menu Helper.zip`.
- `Resource Packs/Mod Menu Helper/` — Source terjemahan 8 bahasa untuk deskripsi & marker Mod Menu.
- `scripts/` — Script verifikasi:
  - `verify_configs.py` — Memvalidasi seluruh config AO (Smooth Boot thread=3, MidnightControls TOUCHSCREEN, Sodium minimal, YOSBR `options.txt`, dll.).
  - `verify_lang.py` — Memvalidasi konsistensi key, marker, dan format minified 8 file bahasa.
- `CurseForge/` & `Modrinth/` — Folder metadata/panduan untuk distribusi masing-masing platform.
- `.github/workflows/release.yml` — Build otomatis `.mrpack` dan upload ke GitHub Releases.

## Workflow Pengembangan Lokal
```bash
# 1. Verifikasi config & bahasa
python3 scripts/verify_configs.py Packwiz/1.18.2/config/yosbr
python3 scripts/verify_lang.py "Resource Packs/Mod Menu Helper/assets/modmenu/lang"

# 2. Rebuild Mod Menu Helper.zip jika ada perubahan lang
(cd "Resource Packs/Mod Menu Helper" && zip -r "../../Packwiz/1.18.2/resourcepacks/Mod Menu Helper.zip" pack.mcmeta assets)

# 3. Refresh index & export .mrpack
cd Packwiz/1.18.2
packwiz refresh
packwiz modrinth export -o ../../dist/Android-Optimized-test.mrpack
```
