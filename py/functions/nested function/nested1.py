def outer():
    print("Outer function started")
    def inner():
        print("Inner function executed")
    print("Outer function calling inner function")
    inner()
outer()
