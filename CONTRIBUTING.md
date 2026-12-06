# Contributing to Android Optimized

Terima kasih sudah tertarik berkontribusi ke **Android Optimized (AO)**!

## Apa yang Bisa Dikontribusikan?
1. **Laporan Bug / Crash di Launcher Android**:
   - Sertakan nama launcher (Zalith, FCL, PojavLauncher), renderer (MobileGlues, Zink, GL4ES, Angle), perangkat/SoC, dan file `latest.log` atau crash report.
2. **Usulan Mod atau Pengaturan**:
   - Pastikan mod berfokus pada performa, kompatibilitas Android, atau pengganti fitur OptiFine ringan.
   - Hindari mod yang membutuhkan native library desktop (Windows/Linux/macOS) tanpa dukungan Android.
3. **Terjemahan Mod Menu Helper**:
   - Edit file di `Resource Packs/Mod Menu Helper/assets/modmenu/lang/`.
   - Jalankan `python3 scripts/verify_lang.py "Resource Packs/Mod Menu Helper/assets/modmenu/lang"` sebelum membuat Pull Request.

## Checklist Sebelum Pull Request
- [ ] Perubahan config di `Packwiz/<versi>/config/yosbr/` lulus `python3 scripts/verify_configs.py`.
- [ ] Perubahan file bahasa lulus `python3 scripts/verify_lang.py`.
- [ ] `packwiz refresh` sudah dijalankan jika ada perubahan mod, config, atau resource pack.
- [ ] Dites minimal di satu launcher Android (Zalith / FCL / PojavLauncher).
