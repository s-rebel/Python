def bride1(func):
    def inner():
        print("Hair cut")
        print("Facials")
        print("Nail polish")
        print("Eyebrows")
        return func()
    return inner

def bride2(func):
    def inner():
        print("Bangles")
        print("Jewellery")
        print("Sari")
        print("Perfume")
        return func()
    return inner

@bride1
@bride2
def wish():
    print("Now looking heroine")
print(wish())
#Execution is from top to bottom
