class Movie:
    def __init__(self,mname,mhero,mheroine,mrating):
        self.name=mname
        self.hero=mhero
        self.heroine=mheroine
        self.rating=mrating

    def info(self):
        print("Movie name:",self.name)
        print("Movie hero:",self.hero)
        print("Movie heroine:",self.heroine)
        print("Movie rating:",self.rating)
        print()

m=[Movie('Newton','Rajkumar','Trisha',8.9),
   Movie('3 idoits','Amir','Kareena',9.0),
   Movie('Paa','Irfan','Deepika',8.5),
   Movie('Airlift','Akshay','XYZ',9.8)]

for x in m:
    x.info()
