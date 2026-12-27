# Stick War Mod Menu

Rancangan mod menu Android untuk pengujian offline.

## Fitur yang dituju
- Tombol overlay untuk membuka/menutup menu.
- Bagian **Munculkan Karakter** untuk memilih unit yang sudah tersedia.
- Boss Giant memakai rig Giant asli dan attachment `upgrades/FinalGiantSkull`.
- Pengujian dibatasi ke sesi latihan offline; tidak mengubah server, akun, atau transaksi.

## Status teknis
Konfigurasi menu sudah dibuat. Ini belum merupakan mod menu yang tertanam di game.
Pemetaan ID unit dan metode pemanggilan unit saat pertandingan belum terverifikasi.
Karena itu, tombol spawn belum dapat menjalankan aksi di APK dan APK belum dibangun.

## Langkah integrasi berikutnya
1. Petakan referensi unit dan prefab pada bundle `units_assets_all`.
2. Temukan pemanggil unit yang digunakan mode latihan offline.
3. Implementasikan overlay Unity dan hubungkan tombol spawn ke referensi unit yang terverifikasi.
4. Bangun, tanda tangani, lalu uji APK pada perangkat Android.
