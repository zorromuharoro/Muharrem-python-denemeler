class BLTouch:
    def __init__(self):
        self.prob = "up"   
        self.z = -2.0      
        self.m = []        

    def prob_hareket(self, y):
        self.prob = y
        return f"Prob {y}"

    def olcum(self):
        if self.prob != "down": return "Prob indir!"
        self.m = [{"p":i, "z":round(self.z + (i%5)/10, 1)} for i in range(9)]
        return "OK"

    def rapor(self):
        return "\n".join([f"{n['p']}: {n['z']}" for n in self.m]) if self.m else "Boş"

def main():
    b = BLTouch()
    while 1:
        print("\n1:İndir 2:Kaldır 3:Ölç 4:Rapor 5:Çık")
        s = input(">")
        if s == "5": break
        try:
            if s == "1": print(b.prob_hareket("down"))
            elif s == "2": print(b.prob_hareket("up"))
            elif s == "3": print(b.olcum())
            elif s == "4": print(b.rapor())
        except: print("!")

main()