class Series:
    def s1(self,name,hero,genre,rating):
        self.name=name
        self.hero=hero
        self.genre=genre
        self.rating=rating

    def info(self):
        print("Series name:",self.name)
        print("Series hero:",self.hero)
        print("Series genre:",self.genre)
        print("Series rating:",self.rating)
        print()

s=Series()
s.s1('Mirazapur','Pankaj Tripathi','Crime',8.5)
s.info()
