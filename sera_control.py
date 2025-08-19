class SeraKontrol:
    def __init__(self):
        self.ph = 5.5
        self.ec = 1110
    
    def ph_ayar(self):
        if self.ph < 5.5:
            self.ph += 0.5
        if self.ph > 8:
            self.ph -= 0.5
        
    
    