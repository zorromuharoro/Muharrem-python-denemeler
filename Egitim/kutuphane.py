genres = ("Fiction", "Science", "History")

books = [
    ("1984", "Fiction", 18),
    ("A Brief History of Time", "Science", 22),
    ("Sapiens", "History", 25)
]

class Book:
    def __init__(self, title, genre, price):
        self.title = title
        self.genre = genre
        self.price = price
    
    def info(self):
        return f"'{self.title}' [{self.genre}] - ${self.price}"
    
apply_discount = lambda price : price * 0.75

for title, genre, price in books:
    book = Book(title, genre, price)
    if price > 18:
        print(f"{book.info()} (İndirimli: ${apply_discount(price):.2f})")
    else:
        print(book.info())

index = 0
while index < len(books):
    print(f"Kitap işleniyor: {books[index][0]}")
    index += 1
