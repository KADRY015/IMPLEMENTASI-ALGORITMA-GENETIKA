Kode di atas adalah program berbasis menu untuk mendemonstrasikan langkah demi langkah proses Algoritma Genetika (GA) dengan studi kasus menebak kata dari Kamus Bahasa Pangkep (misalnya kata "BAJIKI", "BALLA", dll.).

Secara singkat, program ini bekerja melalui tahapan berikut:

Pencarian Konvensional (Menu 1-2): Menampilkan semua isi kamus atau mencari arti kata secara langsung.

Inisialisasi GA (Menu 3-4): Pengguna memilih satu kata target (misal: "BALLA"). Program kemudian mengacak 4 string (individu/populasi awal) dengan panjang karakter yang sama.

Evaluasi Fitness (Menu 5): Menghitung seberapa mirip string acak tersebut dengan kata target. Semakin banyak huruf yang cocok di posisi yang benar, semakin tinggi nilai fitness-nya.

Seleksi Roulette Wheel (Menu 6): Memilih induk (parent) secara acak proporsional. Individu dengan nilai fitness tinggi punya peluang lebih besar untuk terpilih.

Crossover & Mutasi (Menu 7-8): Mengawinkan pasangan induk terpilih dengan memotong dan menukar bagian karakternya (crossover), lalu mengacak sebagian kecil hurufnya (mutasi) untuk memunculkan variasi baru.

Evaluasi Akhir (Menu 9): Menghitung kembali nilai fitness dari anak-anak hasil kawin silang dan mutasi untuk melihat apakah kata target sudah berhasil terbentuk di generasi baru.
