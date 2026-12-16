import json

def load_data(file_path):
    """ Loads an JSON file """
    with open(file_path, "r", encoding="utf-8") as handle:
        return json.load(handle)

def all_animal(show_animals):
    """Read data from animals_data.json"""
    output = ""
    for animal in show_animals:
        output  += '<li class="cards__item"><br>'
        if "name" in animal:
            name = animal["name"]
            output += f"Name: {name}<br>\n"

        characteristics = animal.get("characteristics", {})

        if "diet" in characteristics:
            diet = characteristics["diet"]
            output += f"Diet: {diet}<br>\n"

        if "locations" in animal:
            if len(animal["locations"]) > 0:
                location = animal["locations"]
                output += f"Location: {location[0]}<br>\n"

        if "type" in characteristics:
            animal_type = characteristics["type"]
            output += f"Type: {animal_type}<br>\n"

        output += '</li>'
    return output

def load_html(html_path):
    """ Loads an HTML-Code """
    with open(html_path, "r") as show_html:
        html = show_html.read()

        return html

def new_html(animal_html):
    """Write new HTML"""
    with open("animal.html", "w", encoding="utf-8") as animals:
        animals.write(animal_html)

def main():
    animals_data = load_data("animals_data.json")
    html_code = "animals_template.html"

    show_animals = all_animal(animals_data)
    show_html = load_html(html_code)
    show_html = show_html.replace("__REPLACE_ANIMALS_INFO__", show_animals)
    new_html(show_html)

if __name__ == "__main__":
    main()