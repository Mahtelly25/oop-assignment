class Book:
 
    def __init__(self, title, author, publication_year):
        self.title = title
        self.author = author
        self.publication_year = publication_year
        print(f"A new book has been added: '{self.title}' by {self.author}!")

    def display_info(self):
        print(f"\n--- {self.title} ---")
        print(f"Author: {self.author}")
        print(f"Publication Year: {self.publication_year}")

    def read(self):
        print(f"You are now reading '{self.title}'.")


class FictionBook(Book):
    def __init__(self, title, author, publication_year, genre):
        super().__init__(title, author, publication_year)
        self.genre = genre
        print(f"'{self.title}' is a fiction book!")

    def display_info(self):

        super().display_info() 
        print(f"Genre: {self.genre}")

    def read(self):

        print(f"You are immersing yourself in the world of the {self.genre} novel '{self.title}'.")


print("--- Activity 1 Demonstration ---")
book1 = Book("The Hitchhiker's Guide to the Galaxy", "Douglas Adams", 1979)
book1.display_info()
book1.read()

book2 = FictionBook("Dune", "Frank Herbert", 1965, "Science Fiction")
book2.display_info()
book2.read()

print("\n" + "="*50 + "\n")





class Vehicle:

    def move(self):
        raise NotImplementedError("Subclass must implement abstract method")


class Car(Vehicle):

    def move(self):
        print("The car is driving down the road.")


class Plane(Vehicle):
    def move(self):
        print("The plane is flying high in the sky.")


class Boat(Vehicle):
    def move(self):
        print("The boat is sailing on the water.")

print("--- Activity 2 Demonstration ---")

vehicles = [
    Car(),
    Plane(),
    Boat()
]

for vehicle in vehicles:
    vehicle.move()

