import random
import string

uzunluk = int(input("Şifrenizin uzunluğunu girin: "))
sifre = ''.join(random.choice(string.ascii_letters + string.digits + '!@#$%') for _ in range(uzunluk))
print(f"\n🔐 Oluşturulan Şifre: {sifre}")