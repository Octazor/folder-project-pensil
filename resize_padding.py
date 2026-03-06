import os
from PIL import Image, ImageOps

# === KONFIGURASI FOLDER ===
# Ganti dengan nama folder tempat kamu menyimpan foto asli (yang isinya 71 gambar per kelas)
folder_input = "data_asli" 
# Nama folder baru untuk menyimpan hasil yang sudah ukuran 224x224
folder_output = "dataset_final" 

# Ukuran target sesuai standar tugasmu (rasio 1:1)
target_size = (224, 224)
# Warna padding/latar tambahan (RGB: 255, 255, 255 adalah Putih)
padding_color = (255, 255, 255) 

# Daftar kelas
kelas_pensil = ["pensil_kayu", "pensil_mekanik"]

print("Memulai proses Padding dan Resize...")

for kelas in kelas_pensil:
    path_input = os.path.join(folder_input, kelas)
    path_output = os.path.join(folder_output, kelas)
    
    # Buat folder output jika belum ada
    if not os.path.exists(path_output):
        os.makedirs(path_output)
    
    # Periksa apakah folder input ada
    if not os.path.exists(path_input):
        print(f"Folder {path_input} tidak ditemukan. Lewati...")
        continue

    counter = 1
    # Proses semua file di dalam folder kelas
    for filename in os.listdir(path_input):
        if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
            img_path = os.path.join(path_input, filename)
            
            try:
                # Buka gambar
                with Image.open(img_path) as img:
                    # Pastikan format warna adalah RGB
                    if img.mode != 'RGB':
                        img = img.convert('RGB')
                    
                    # AJAIBNYA DI SINI: ImageOps.pad otomatis mempertahankan rasio (tidak gepeng),
                    # menambahkan padding putih, dan me-resize ke 224x224
                    img_padded = ImageOps.pad(img, target_size, method=Image.Resampling.LANCZOS, color=padding_color)
                    
                    # Simpan gambar dengan nama yang rapi (format: nama_kelas_001.jpg)
                    nama_baru = f"{kelas}_{counter:03d}.jpg"
                    simpan_path = os.path.join(path_output, nama_baru)
                    img_padded.save(simpan_path, "JPEG", quality=95)
                    
                    counter += 1
            except Exception as e:
                print(f"Gagal memproses file {filename}: {e}")
                
    print(f"Selesai memproses {counter - 1} gambar untuk kelas: {kelas}")

print("\nProses selesai! Silakan cek folder", folder_output)