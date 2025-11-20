class Osoba:
    def __init__(self, jmeno, prijmeni, vek, id_osoby, fakulta):
        self.jmeno = jmeno
        self.prijmeni = prijmeni
        self.vek = vek
        self.id_osoby = id_osoby
        self.fakulta = fakulta
        
    def info(self): 
        return f"{self.jmeno} {self.prijmeni}, {self.vek} let, ID:{self.id_osoby}, Fakulta:{self.fakulta}"


class Student(Osoba):
    def __init__(self, jmeno, prijmeni, vek, id_osoby, fakulta, rocnik):
        super().__init__(jmeno, prijmeni, vek, id_osoby, fakulta)
        self.rocnik = rocnik

    def info(self):
        return f"{self.jmeno} {self.prijmeni} studuje na fakultě {self.fakulta}."


class Profesor(Osoba):
    def __init__(self, jmeno, prijmeni, vek, id_osoby, fakulta, titul):
        super().__init__(jmeno, prijmeni, vek, id_osoby, fakulta)
        self.titul = titul
        
    def info(self): 
        return f"Profesor {self.titul} {super().info()}"

    def uci(self):
        return f"Profesor {self.prijmeni} učí na fakultě {self.fakulta}."


import random

jmena = ["Jan", "Petr", "Lucie", "Lukáš", "Karel", "Tomáš", "Eva"]
prijmeni = ["Novák", "Svoboda", "Černá", "Dvořák", "Procházka", "Urban", "Král"]
fakulty = ["FI", "FAV", "FPE", "FPR", "FST"]

objekty = []

for i in range(50):
    if random.choice([True, False]):
        s = Student(
            random.choice(jmena),
            random.choice(prijmeni),
            random.randint(18, 30),
            f"S{i}",
            random.choice(fakulty),
            random.randint(1, 5)
        )
        objekty.append(s)
    else:
        p = Profesor(
            random.choice(jmena),
            random.choice(prijmeni),
            random.randint(30, 70),
            f"P{i}",
            random.choice(fakulty),
            random.choice(["Ph.D.", "Doc.", "Prof."])
        )
        objekty.append(p)


print("VÝPIŠ 50 OBJEKTU\n")
for i, o in enumerate(objekty, 1):
    print(f"{i}. {o.info()}")
  
def vytvor_manualne():
    print("\nVytvoření vlastní osoby:")
    typ = input("Zadej typ (student/profesor):").strip().lower()

    j = input("Jméno:")
    p = input("Příjmení:")
    v = int(input("Věk:"))
    id = input("ID osoby:")
    f = input("Fakulta:")

    if typ == "student":
        r = int(input("Ročník:"))
        osoba = Student(j, p, v, id, f, r)
    else:
        t = input("Titul:")
        osoba = Profesor(j, p, v, id, f, t)

    print("\nVytvořen objekt:")
    print(osoba.info())
