from .models import CarMake, CarModel

CARS = {
    "NISSAN": ("Great cars. Japanese technology", [
        ("Pathfinder", "SUV"), ("Qashqai", "SUV"), ("XTRAIL", "SUV"),
    ]),
    "Mercedes": ("Great cars. German technology", [
        ("A-Class", "SEDAN"), ("C-Class", "SEDAN"), ("E-Class", "SEDAN"),
    ]),
    "Audi": ("Great cars. German technology", [
        ("A4", "SEDAN"), ("A5", "SEDAN"), ("A6", "SEDAN"),
    ]),
    "Kia": ("Great cars. Korean technology", [
        ("Sorrento", "SUV"), ("Carnival", "SUV"), ("Cerato", "SEDAN"),
    ]),
    "Toyota": ("Great cars. Japanese technology", [
        ("Corolla", "SEDAN"), ("Camry", "SEDAN"), ("Kluger", "SUV"),
    ]),
}


def initiate():
    for make_name, (description, models) in CARS.items():
        make = CarMake.objects.create(name=make_name, description=description)
        for model_name, car_type in models:
            CarModel.objects.create(
                car_make=make, name=model_name, type=car_type, year=2023
            )
