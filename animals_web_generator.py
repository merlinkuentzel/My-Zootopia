import json

def load_data(file_path):
    """ Loads a JSON file """
    with open(file_path, "r", encoding="utf-8") as handle:
        return json.load(handle)

def all_animal(show_animals):
    for animal in show_animals:
        if "name" in animal:
            name = animal["name"]
            print(f"Name: {name}")

        characteristics = animal.get("characteristics", {})

        if "diet" in characteristics:
            diet = characteristics["diet"]
            print(f"Diet: {diet}")

        if "locations" in animal:
            if len(animal["locations"]) > 0:
                location = animal["locations"]
                print(f"Location: {location[0]}")

        if "type" in characteristics:
            animal_type = characteristics["type"]
            print(f"Type: {animal_type}")

        print()

animals_data = load_data("animals_data.json")

def main():
    all_animal(animals_data)

if __name__ == "__main__":
    main()