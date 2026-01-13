class Kitob:
    def __init__(self, nom, muallif):
        self.nom = nom
        self.muallif = muallif
        self.ijarada = False

    def ijaraga_berish(self):
        if not self.ijarada:
            self.ijarada = True
            print(f"{self.nom} ijaraga berildi")
        else:
            print("Kitob allaqachon ijarada")

    def qaytarish(self):
        if self.ijarada:
            self.ijarada = False
            print(f"{self.nom} qaytarildi")
        else:
            print("Kitob ijarada emas")

    def malumot(self):
        holat = "Ijarada" if self.ijarada else "Mavjud"
        print(f"{self.nom} - {self.muallif} ({holat})")


kitob1 = Kitob("Python Asoslari", "Guido van Rossum")
kitob1.malumot()
kitob1.ijaraga_berish()
kitob1.malumot()
