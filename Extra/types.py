def add(firstName : str | list[int] , lastName : str = None):
    return firstName.capitalize() + " " + lastName

firstName = "John"
lastName = "Smith"

name = add(firstName, lastName)
print(name)