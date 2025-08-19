vakitler = [
        ("Sabah", "05:30"),
        ("Öğle", "13:00"),
        ("İkindi", "16:30"),
        ("Akşam", "19:45"),
        ("Yatsı", "21:15")
    ]

    def __init__(self, tarih, saat):
        self.tarih = tarih
        self.saat = saat

    def __str__(self):
        return f"{self.tarih} {self.saat}"

    def __repr__(self):
        return f"{self.tarih} {self.saat}"

    def __eq__(self, other):
        return self.tarih == other.tarih and self.saat == other.saat

    def __lt__(self, other):
        return self.tarih < other.tarih or (self.tarih == other.tarih and self.saat < other.saat)

    def __gt__(self, other):
        return self.tarih > other.tarih or (self.tarih == other.tarih and self.saat > other.saat)

    def __le__(self, other):
        return self.tarih <= other.tarih or (self.tarih == other.tarih and self.saat <= other.saat)

    def __ge__(self, other):
        return self.tarih >= other.tarih or (self.tarih == other.tarih and self.saat >= other.saat)

    @classmethod
    def from_str(cls, string):
        tarih, saat = string.split()
        return cls(tarih, saat)

    @staticmethod
    def from_date(date):
        return Vakit(date.strftime("%d/%m/%Y"), date.strftime("%H:%M"))

    @classmethod
    def from_datetime(cls, datetime):