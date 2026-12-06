# Packwiz Workspace

Setiap versi Minecraft disimpan di folder terpisah (`Packwiz/<mc-version>/`), mengikuti struktur **Fabulously Optimized**.

## Perintah Umum

Pastikan `packwiz` sudah terinstall (`go install github.com/packwiz/packwiz@latest`).

```bash
cd Packwiz/1.18.2

# Refresh index setelah mengedit config atau resourcepack
packwiz refresh

# Update semua mod
packwiz update --all

# Export menjadi file .mrpack untuk launcher Android
packwiz modrinth export -o Android-Optimized-4.0.0-1.18.2.mrpack
```
