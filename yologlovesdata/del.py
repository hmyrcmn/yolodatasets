import os

# İşlem yapılacak dizini belirtin
directory = r"C:\Users\humey\Desktop\KUL\yoloDATA\Eldiven3ek-20250305T081610Z-001\Eldiven3ek"

for filename in os.listdir(directory):
    if len(filename) > 4:  # Dosya adı 4 karakterden uzunsa işlem yap
        new_name = filename[4:]  # İlk 4 karakteri sil
        old_path = os.path.join(directory, filename)
        new_path = os.path.join(directory, new_name)
        os.rename(old_path, new_path)  # Dosya adını değiştir

print("İşlem tamamlandı!")
