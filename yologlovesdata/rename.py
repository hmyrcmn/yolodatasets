import os

folder_path = r"C:\Users\humey\Desktop\KUL\yoloDATA\Eldiven_2-20250305T081614Z-001\Eldiven_2"  # Kendi klasör yolunuzu buraya yazın

for filename in os.listdir(folder_path):
    old_path = os.path.join(folder_path, filename)
    
    # Dosya olup olmadığını kontrol et
    if os.path.isfile(old_path):
        new_filename = f"glv1{filename}"
        new_path = os.path.join(folder_path, new_filename)
        
        # Dosya adını değiştir
        os.rename(old_path, new_path)

print("Tüm dosya adları değiştirildi.")
