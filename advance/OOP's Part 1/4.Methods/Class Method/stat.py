class Animal:
    legs=4

    @classmethod
    def walk(cls,name):
        print('{} is walk with {}'.format(name,Animal.legs))#cls.legs

Animal.walk('cat')
Animal.walk('dog')
