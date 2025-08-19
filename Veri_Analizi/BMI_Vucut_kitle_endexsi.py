import sys
import logging
import json
from datetime import datetime
from typing import Union, Dict, List, Tuple
import matplotlib.pyplot as plt
import numpy as np
from dataclasses import dataclass
from enum import Enum

# Logging konfigürasyonu
logging.basicConfig(
    filename='bmi_calculator.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

class Gender(Enum):
    MALE = "E"
    FEMALE = "K"

@dataclass
class Person:
    name: str
    age: int
    gender: Gender
    height: float
    weight: float
    bmi: float = 0.0
    bmi_category: str = ""
    health_risks: List[str] = None
    recommendations: List[str] = None
    measurement_date: datetime = None

    def __post_init__(self):
        self.measurement_date = datetime.now()
        self.health_risks = []
        self.recommendations = []

class BMICalculator:
    BMI_CATEGORIES = {
        (0, 18.5): "Zayıf",
        (18.5, 24.9): "Normal kilolu",
        (25, 29.9): "Fazla kilolu",
        (30, 34.9): "1. Derece Obez",
        (35, 39.9): "2. Derece Obez",
        (40, float('inf')): "3. Derece (Morbid) Obez"
    }

    HEALTH_RISKS = {
        "Zayıf": [
            "Bağışıklık sistemi zayıflığı",
            "Osteoporoz riski",
            "Anemi",
            "Kas kütlesi kaybı"
        ],
        "Normal kilolu": ["Düşük sağlık riski"],
        "Fazla kilolu": [
            "Kalp hastalığı",
            "Tip 2 diyabet",
            "Hipertansiyon",
            "Metabolik sendrom"
        ],
        "1. Derece Obez": [
            "Yüksek kalp hastalığı riski",
            "Yüksek diyabet riski",
            "Eklem problemleri",
            "Uyku apnesi"
        ],
        "2. Derece Obez": [
            "Ciddi kalp hastalıkları",
            "İleri derece diyabet",
            "Uyku apnesi",
            "Karaciğer yağlanması"
        ],
        "3. Derece (Morbid) Obez": [
            "Çok yüksek mortalite riski",
            "Ciddi mobilitie problemleri",
            "Organ yetmezliği riski",
            "Ciddi solunum problemleri"
        ]
    }

    RECOMMENDATIONS = {
        "Zayıf": [
            "Dengeli ve kalorisi yüksek beslenme",
            "Protein açısından zengin gıdalar tüketme",
            "Düzenli egzersiz ve kas güçlendirme",
            "Vitamin ve mineral takviyeleri"
        ],
        "Normal kilolu": [
            "Sağlıklı beslenme alışkanlıklarını koruma",
            "Düzenli egzersiz yapma",
            "Yıllık sağlık kontrolü"
        ],
        "Fazla kilolu": [
            "Kalori alımını azaltma",
            "Düzenli egzersiz yapma",
            "Şeker ve işlenmiş gıdaları sınırlama",
            "Su tüketimini artırma"
        ],
        "1. Derece Obez": [
            "Profesyonel diyetisyen desteği",
            "Düzenli egzersiz programı",
            "Stres yönetimi",
            "Uyku düzenini iyileştirme"
        ],
        "2. Derece Obez": [
            "Obezite uzmanına başvurma",
            "Kişiye özel egzersiz programı",
            "Beslenme danışmanlığı",
            "Düzenli sağlık kontrolü"
        ],
        "3. Derece (Morbid) Obez": [
            "Acilen obezite uzmanına başvurma",
            "Bariatrik cerrahi değerlendirmesi",
            "Kapsamlı sağlık kontrolü",
            "Psikolojik destek"
        ]
    }

    def __init__(self):
        self.people: List[Person] = []
        self.load_data()

    def calculate_bmi(self, weight: float, height: float) -> float:
        try:
            if height < 0.5 or height > 2.5:  # Gerçekçi boy aralığı kontrolü
                raise ValueError("Boy değeri 0.5 ile 2.5 metre arasında olmalıdır.")
            if weight < 20 or weight > 300:  # Gerçekçi kilo aralığı kontrolü
                raise ValueError("Kilo değeri 20 ile 300 kg arasında olmalıdır.")
                
            bmi = weight / (height ** 2)
            logging.info(f"BMI hesaplandı: {bmi:.2f}")
            return round(bmi, 2)
        except ZeroDivisionError:
            logging.error("Boy değeri sıfır olamaz!")
            raise ValueError("Boy değeri sıfır olamaz!")

    def get_bmi_category(self, bmi: float) -> str:
        for (lower, upper), category in self.BMI_CATEGORIES.items():
            if lower <= bmi < upper:
                return category
        return "Geçersiz BMI"

    def get_health_risks(self, category: str) -> List[str]:
        return self.HEALTH_RISKS.get(category, ["Bilinmeyen sağlık riskleri"])

    def get_recommendations(self, category: str) -> List[str]:
        return self.RECOMMENDATIONS.get(category, ["Genel sağlık önerileri"])

    def process_person(self, person: Person) -> None:
        person.bmi = self.calculate_bmi(person.weight, person.height)
        person.bmi_category = self.get_bmi_category(person.bmi)
        person.health_risks = self.get_health_risks(person.bmi_category)
        person.recommendations = self.get_recommendations(person.bmi_category)
        self.people.append(person)
        logging.info(f"Kişi işlendi: {person.name}")

    def display_results(self, person: Person) -> None:
        print("\n" + "="*50)
        print(f"BMI Sonuçları - {person.name}")
        print("="*50)
        if isinstance(person.measurement_date, datetime):
            print(f"Ölçüm Tarihi: {person.measurement_date.strftime('%d/%m/%Y %H:%M')}")
        else:
            print(f"Ölçüm Tarihi: {person.measurement_date}")
        print(f"Yaş: {person.age}")
        print(f"Cinsiyet: {'Erkek' if person.gender == Gender.MALE else 'Kadın'}")
        print(f"Boy: {person.height:.2f} m")
        print(f"Kilo: {person.weight:.1f} kg")
        print(f"BMI: {person.bmi:.2f}")
        print(f"Kategori: {person.bmi_category}")
        
        print("\nSağlık Riskleri:")
        for risk in person.health_risks:
            print(f"• {risk}")
        
        print("\nÖneriler:")
        for recommendation in person.recommendations:
            print(f"• {recommendation}")
        print("="*50)

    def save_data(self) -> None:
        try:
            data = []
            for person in self.people:
                person_dict = vars(person)
                person_dict['gender'] = person.gender.value
                person_dict['measurement_date'] = person.measurement_date.isoformat()
                data.append(person_dict)
            
            with open('bmi_data.json', 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=4, ensure_ascii=False)
            logging.info("Veriler kaydedildi")
        except IOError as e:
            logging.error(f"Veri kaydetme hatası: {str(e)}")
            raise

    def load_data(self) -> None:
        try:
            with open('bmi_data.json', 'r', encoding='utf-8') as f:
                data = json.load(f)
            for person_data in data:
                try:
                    person_data['gender'] = Gender(person_data['gender'])
                    if isinstance(person_data['measurement_date'], str):
                        person_data['measurement_date'] = datetime.fromisoformat(person_data['measurement_date'])
                    self.people.append(Person(**person_data))
                except (ValueError, KeyError) as e:
                    logging.error(f"Kişi verisi yükleme hatası: {str(e)}")
                    continue
            logging.info("Veriler yüklendi")
        except FileNotFoundError:
            logging.info("Veri dosyası bulunamadı. Yeni bir dosya oluşturulacak.")
        except json.JSONDecodeError as e:
            logging.error(f"JSON dosya okuma hatası: {str(e)}")
            raise
        except IOError as e:
            logging.error(f"Dosya okuma hatası: {str(e)}")
            raise

    def generate_report(self) -> None:
        try:
            categories = list(self.BMI_CATEGORIES.values())
            counts = [sum(1 for person in self.people if person.bmi_category == category) for category in categories]
            
            # BMI Dağılım Grafiği
            plt.figure(figsize=(12, 6))
            plt.bar(categories, counts)
            plt.title('BMI Kategori Dağılımı')
            plt.xlabel('BMI Kategorileri')
            plt.ylabel('Kişi Sayısı')
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.savefig('bmi_distribution.png')
            plt.close()  # Grafik kapatıldı
            
            # Yaş-BMI İlişki Grafiği
            plt.figure(figsize=(12, 6))
            ages = [person.age for person in self.people]
            bmis = [person.bmi for person in self.people]
            plt.scatter(ages, bmis)
            plt.title('Yaş-BMI İlişkisi')
            plt.xlabel('Yaş')
            plt.ylabel('BMI')
            plt.tight_layout()
            plt.savefig('age_bmi_correlation.png')
            plt.close()  # Grafik kapatıldı
            
            # Detaylı Rapor
            with open('bmi_report.txt', 'w', encoding='utf-8') as f:
                f.write("BMI Raporu\n")
                f.write("="*50 + "\n\n")
                f.write(f"Rapor Tarihi: {datetime.now().strftime('%d/%m/%Y %H:%M')}\n\n")
                
                f.write("Kategori Dağılımı:\n")
                for category, count in zip(categories, counts):
                    f.write(f"{category}: {count} kişi\n")
                
                f.write(f"\nToplam kişi sayısı: {len(self.people)}\n\n")
                
                f.write("Ortalama Değerler:\n")
                f.write(f"Ortalama Yaş: {np.mean(ages):.1f}\n")
                f.write(f"Ortalama BMI: {np.mean(bmis):.1f}\n")
                
                f.write("\nCinsiyet Dağılımı:\n")
                male_count = sum(1 for person in self.people if person.gender == Gender.MALE)
                female_count = sum(1 for person in self.people if person.gender == Gender.FEMALE)
                f.write(f"Erkek: {male_count}\n")
                f.write(f"Kadın: {female_count}\n")
            
            logging.info("BMI raporu ve grafikleri oluşturuldu")
        except Exception as e:
            logging.error(f"Rapor oluşturma hatası: {str(e)}")
            raise

def get_float_input(prompt: str, min_value: float = 0.0, max_value: float = float('inf')) -> float:
    while True:
        try:
            value = float(input(prompt))
            if value <= min_value or value > max_value:
                raise ValueError
            return value
        except ValueError:
            print(f"Lütfen {min_value} ile {max_value} arasında geçerli bir sayı girin.")

def get_int_input(prompt: str, min_value: int = 1, max_value: int = 150) -> int:
    while True:
        try:
            value = int(input(prompt))
            if value < min_value or value > max_value:
                raise ValueError
            return value
        except ValueError:
            print(f"Lütfen {min_value} ile {max_value} arasında geçerli bir sayı girin.")

def get_gender_input() -> Gender:
    while True:
        gender = input("Cinsiyet (E/K): ").upper()
        try:
            return Gender(gender)
        except ValueError:
            print("Lütfen 'E' veya 'K' girin.")

def main():
    calculator = BMICalculator()
    
    while True:
        try:
            print("\n" + "="*50)
            print("Vücut Kitle Endeksi (BMI) Hesaplama ve Analiz Programı")
            print("="*50)
            print("1. Yeni kişi ekle")
            print("2. Tüm kişileri göster")
            print("3. Rapor oluştur")
            print("4. Çıkış")
            print("="*50)
            
            choice = input("\nSeçiminiz (1-4): ")
            
            if choice == '1':
                print("\nYeni Kişi Bilgileri")
                print("-"*30)
                name = input("İsim: ").strip()
                age = get_int_input("Yaş: ")
                gender = get_gender_input()
                weight = get_float_input("Kilo (kg): ", 20, 300)
                height = get_float_input("Boy (m): ", 0.5, 2.5)
                
                person = Person(name, age, gender, height, weight)
                calculator.process_person(person)
                calculator.display_results(person)
                calculator.save_data()
            
            elif choice == '2':
                if not calculator.people:
                    print("\nHenüz kayıtlı kişi bulunmamaktadır.")
                    continue
                    
                print("\nKayıtlı Tüm Kişiler")
                print("="*50)
                for person in calculator.people:
                    calculator.display_results(person)
            
            elif choice == '3':
                if not calculator.people:
                    print("\nRapor oluşturmak için en az bir kişi kaydı gereklidir.")
                    continue
                    
                calculator.generate_report()
                print("\nRapor başarıyla oluşturuldu!")
                print("Oluşturulan dosyalar:")
                print("- bmi_report.txt")
                print("- bmi_distribution.png")
                print("- age_bmi_correlation.png")
            
            elif choice == '4':
                print("\nProgramdan çıkılıyor...")
                sys.exit(0)
            
            else:
                print("\nGeçersiz seçim. Lütfen 1-4 arasında bir sayı girin.")
        except Exception as e:
            logging.error(f"Program hatası: {str(e)}")
            print(f"\nBir hata oluştu: {str(e)}")
            print("Lütfen tekrar deneyin.")

if __name__ == "__main__":
    main()