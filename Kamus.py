import random

# DATABASE KAMUS BAHASA MAKASSAR
KAMUS = {
    "BAJIKI": "Baik / Bagus",
    "BALLA": "Rumah",
    "TINRO": "Tidur",
    "BULAENG": "Emas",
    "JAI": "Banyak",
    "BAMBALA": "Nakal",
    "LAKBAK": "Lebar / Luas",
    "RANNU": "Gembira / Senang",
    "LUMPA": "Lompat",
    "BERE": "Memberi / Beri"
}

# Variabel Target diatur dinamis lewat input user
TARGET = ""
PANJANG_TARGET = 0
MUTATION_RATE = 0.1
UKURAN_POPULASI = 4

# Kontrol Alur Menu Bertahap
step_status = 0

# Variabel Global penampung data GA
populasi = []
fitness_scores = []
probabilitas_list = []
kumulatif_list = []
induk_terpilih = []
anak_crossover = []
anak_mutasi = []

def hitung_fitness(kromosom):
    cocok = sum(1 for c, t in zip(kromosom, TARGET) if c == t)
    return cocok / PANJANG_TARGET

def buat_individu():
    return "".join(random.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ") for _ in range(PANJANG_TARGET))

# ==================== IMPLEMENTASI MENU INPUT DINAMIS ====================

def menu_tampilkan_kamus():
    print("\n=== DAFTAR KAMUS BAHASA PANGKEP ===")
    for kata, arti in KAMUS.items():
        print(f"- {kata} : {arti}")

def menu_cari_kata():
    print("\n=== PENCARIAN KATA KONVENSIONAL ===")
    cari = input("Masukkan kata yang dicari: ").upper()
    if cari in KAMUS:
        print(f"Ditemukan! {cari} artinya adalah '{KAMUS[cari]}'")
    else:
        print("Kata tidak ditemukan di dalam kamus.")

def menu_inisialisasi_ga():
    global step_status, TARGET, PANJANG_TARGET, populasi, fitness_scores, induk_terpilih, anak_crossover, anak_mutasi
    print("\n=== MENU 3: JALANKAN ALGORITMA GENETIKA ===")
    
    # Menampilkan kata-kata yang tersedia agar user tidak bingung
    print("Kata yang tersedia di database:")
    print(", ".join(KAMUS.keys()))
    
    input_user = input("\nTentukan KATA TARGET yang ingin dicari via GA: ").upper().strip()
    
    if input_user not in KAMUS:
        print("[!] Peringatan: Kata tersebut tidak ada di kamus, tetapi GA tetap dijalankan.")
    
    # Set parameter target secara dinamis sesuai input user
    TARGET = input_user
    PANJANG_TARGET = len(TARGET)
    
    # Reset data lama kalau user ganti kata target di tengah jalan
    populasi = []
    fitness_scores = []
    induk_terpilih = []
    anak_crossover = []
    anak_mutasi = []
    
    print(f"\n[+] TARGET DISET: '{TARGET}' (Panjang: {PANJANG_TARGET} Karakter)")
    print("[+] Inisialisasi sukses! Silakan lanjut ke MENU 4 untuk membangkitkan populasi awal.")
    step_status = 1 

def menu_tampilkan_populasi():
    global step_status, populasi
    print("\n=== MENU 4: TAMPILKAN POPULASI AWAL ===")
    if step_status < 1:
        print("[!] Silakan tentukan kata target di MENU 3 terlebih dahulu!"); return
    
    print(f"-> TARGET KATA: '{TARGET}'")
    print("-" * 40)
    
    if not populasi:
        populasi = [buat_individu() for _ in range(UKURAN_POPULASI)]
        print("[+] Populasi awal acak berhasil dibangkitkan:")
        
    for i, ind in enumerate(populasi):
        print(f"  Individu {i+1}: {ind}")
        
    if step_status == 1:
        step_status = 2
        print("\n[+] Silakan lanjut ke MENU 5 untuk mengevaluasi nilai fitness.")

def menu_hasil_fitness():
    global step_status, fitness_scores
    print("\n=== MENU 5: HASIL EVALUASI FITNESS ===")
    if step_status < 2:
        print("[!] Kunci belum terbuka. Anda harus melewati MENU 4 terlebih dahulu!"); return
        
    print(f"-> TARGET KATA: '{TARGET}'")
    print("-" * 40)
    
    fitness_scores = [hitung_fitness(ind) for ind in populasi]
    for i, ind in enumerate(populasi):
        print(f"  Individu {i+1}: {ind} | Fitness: {fitness_scores[i]:.4f}")
        
    if step_status == 2:
        step_status = 3
        print("\n[+] Nilai fitness dihitung. Silakan lanjut ke MENU 6 untuk seleksi.")

def menu_seleksi_roulette():
    global step_status, probabilitas_list, kumulatif_list, induk_terpilih
    print("\n=== MENU 6: SELEKSI ROULETTE WHEEL ===")
    if step_status < 3:
        print("[!] Kunci belum terbuka. Anda harus melewati MENU 5 terlebih dahulu!"); return
        
    print(f"-> TARGET KATA: '{TARGET}'")
    print("-" * 40)
    
    total_fitness = sum(fitness_scores)
    if total_fitness == 0:
        probabilitas_list = [1/UKURAN_POPULASI] * UKURAN_POPULASI
    else:
        probabilitas_list = [f/total_fitness for f in fitness_scores]
    
    kumulatif_list = []
    current_c = 0.0
    for p in probabilitas_list:
        current_c += p
        kumulatif_list.append(current_c)
        
    print(f"Total Fitness Generasi: {total_fitness:.4f}\n")
    print(f"{'Individu':<12} | {'Fitness':<10} | {'Prob Seleksi (Pi)':<18} | {'Prob Kumulatif (Ci)':<20}")
    print("-" * 70)
    for i in range(UKURAN_POPULASI):
        print(f"Individu {i+1:<3} ({populasi[i]}) | {fitness_scores[i]:<10.4f} | {probabilitas_list[i]:<18.4f} | {kumulatif_list[i]:<20.4f}")
    
    induk_terpilih = []
    print("\nProses Pengundian Roda Roulette:")
    for r_idx in range(UKURAN_POPULASI):
        r = random.random()
        terpilih = populasi[0]
        for idx, c in enumerate(kumulatif_list):
            if r <= c:
                terpilih = populasi[idx]
                break
        print(f"  Putaran {r_idx+1}: Angka acak r = {r:.4f} -> Terpilih Induk: {terpilih}")
        induk_terpilih.append(terpilih)
        
    if step_status == 3:
        step_status = 4
        print("\n[+] Seleksi selesai. Silakan lanjut ke MENU 7 untuk Crossover.")

def menu_crossover():
    global step_status, anak_crossover
    print("\n=== MENU 7: PROSES CROSSOVER ===")
    if step_status < 4:
        print("[!] Kunci belum terbuka. Anda harus melewati MENU 6 terlebih dahulu!"); return
        
    print(f"-> TARGET KATA: '{TARGET}'")
    print("-" * 40)
    
    anak_crossover = []
    for i in range(0, UKURAN_POPULASI, 2):
        p1 = induk_terpilih[i]
        p2 = induk_terpilih[i+1]
        titik_potong = random.randint(1, PANJANG_TARGET - 1)
        
        c1 = p1[:titik_potong] + p2[titik_potong:]
        c2 = p2[:titik_potong] + p1[titik_potong:]
        
        print(f"\nPasangan Induk: {p1} x {p2} (Titik Potong Indeks: {titik_potong})")
        print(f"  -> Child 1: {c1}")
        print(f"  -> Child 2: {c2}")
        anak_crossover.extend([c1, c2])
        
    if step_status == 4:
        step_status = 5
        print("\n[+] Crossover selesai. Silakan lanjut ke MENU 8 untuk proses Mutasi.")

def menu_mutasi():
    global step_status, anak_mutasi
    print("\n=== MENU 8: PROSES MUTASI GEN ===")
    if step_status < 5:
        print("[!] Kunci belum terbuka. Anda harus melewati MENU 7 terlebih dahulu!"); return
        
    print(f"-> TARGET KATA: '{TARGET}'")
    print("-" * 40)
    
    anak_mutasi = []
    for ind in anak_crossover:
        list_kromosom = list(ind)
        dimutasi = False
        for j in range(PANJANG_TARGET):
            if random.random() < MUTATION_RATE:
                huruf_lama = list_kromosom[j]
                list_kromosom[j] = random.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
                print(f"  [MUTASI DETEKSI] {ind}: Posisi ke-{j+1} berubah ('{huruf_lama}' -> '{list_kromosom[j]}')")
                dimutasi = True
        kromosom_baru = "".join(list_kromosom)
        if not dimutasi:
            print(f"  Kromosom {ind} tetap (tidak mutasi).")
        anak_mutasi.append(kromosom_baru)
        
    if step_status == 5:
        step_status = 6
        print("\n[+] Mutasi gen selesai. Silakan lihat hasil evaluasi akhir di MENU 9.")

def menu_generasi_baru():
    print("\n=== MENU 9: GENERASI BARU (EVALUASI AKHIR) ===")
    if step_status < 6:
        print("[!] Kunci belum terbuka. Anda harus melewati MENU 8 terlebih dahulu!"); return
        
    print(f"-> TARGET KATA CURRENTLY: '{TARGET}'\n")
    
    for i, ind in enumerate(anak_mutasi):
        print(f"--- EVALUASI CHILD {i+1} ('{ind}') ---")
        print(f"{'Posisi':<8} | {'Target':<8} | {'Child':<8} | {'Cocok':<8}")
        print("-" * 40)
        for pos in range(PANJANG_TARGET):
            target_char = TARGET[pos]
            child_char = ind[pos]
            cocok_status = "Ya" if target_char == child_char else "Tidak"
            print(f"{pos+1:<8} | {target_char:<8} | {child_char:<8} | {cocok_status:<8}")
        
        fit = hitung_fitness(ind)
        print(f"-> Fitness({ind}) = {sum(1 for c, t in zip(ind, TARGET) if c == t)}/{PANJANG_TARGET} = {fit:.2f}")
        if fit == 1.0:
            print("[SENSASIONAL] KATA TARGET TELAH BERHASIL KETEMU!")
        print("\n" + "="*40)

def main():
    while True:
        print("\n" + "="*35 + "\n     KAMUS BAHASA PANGKEP    \n" + "="*35)
        print("1. Tampilkan Kamus\n2. Cari Kata\n3. Jalankan Algoritma Genetika \n4. Tampilkan Populasi\n5. Hasil Fitness\n6. Seleksi Roulette\n7. Cross Over\n8. Mutasi\n9. Generasi Baru\n10. Keluar")
        pilihan = input("Pilih menu (1-10): ")
        
        if pilihan == '1': menu_tampilkan_kamus()
        elif pilihan == '2': menu_cari_kata()
        elif pilihan == '3': menu_inisialisasi_ga()
        elif pilihan == '4': menu_tampilkan_populasi()
        elif pilihan == '5': menu_hasil_fitness()
        elif pilihan == '6': menu_seleksi_roulette()
        elif pilihan == '7': menu_crossover()
        elif pilihan == '8': menu_mutasi()
        elif pilihan == '9': menu_generasi_baru()
        elif pilihan == '10': print("Keluar dari program. Ewako!"); break
        else: print("Pilihan tidak valid.")

if __name__ == "__main__":
    main()