import json

def load_data(file_path):
    """Load a JSON file."""
    with open(file_path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def load_html(html_path):
    """Load an HTML template."""
    with open(html_path, "r", encoding="utf-8") as show_html:
        return show_html.read()


def skin_type(skins):
    """Create a list of all skin types."""
    lst_skin_types = ["All skin types"]
    for skin in skins:
        if "skin_type" in skin["characteristics"]:
            if skin["characteristics"]["skin_type"] not in lst_skin_types:
                lst_skin_types.append(skin["characteristics"]["skin_type"])

        else:
            if "Unknown skin type" not in lst_skin_types:
                lst_skin_types.append("Unknown skin type")

    return lst_skin_types


def get_user_skin_type(skin_types):
    """Take user choice of skin type."""
    print("Skin types:")
    print()
    for skin in skin_types:
        print(f"{skin}")

    user_input = input("Choose Skin-Type: ")

    while user_input not in skin_types:
        user_input = input("Invalid choice. Choose again: ")

    return user_input


def animal_by_skin_type(animals, selected_skin_type):
    filtered_animals = []
    for animal in animals:
        if selected_skin_type == "All skin types":
            filtered_animals.append(animal)

        elif "skin_type" in animal["characteristics"] and selected_skin_type == animal["characteristics"]["skin_type"]:
            filtered_animals.append(animal)

        elif selected_skin_type == "Unknown skin type" and "skin_type" not in animal["characteristics"]:
            filtered_animals.append(animal)

    return filtered_animals


def serialize_animal(animal_obj):
    """Generate HTML for a single animal."""
    output = ""
    output += '<li class="cards__item">\n'
    if "name" in animal_obj:
        name = animal_obj["name"]
        output += f'<div class="card__title"><strong>{name}</strong></div>\n'

    characteristics = animal_obj.get("characteristics", {})
    output += '<div class="card__text">\n'
    output += '<ul class="animal-details">\n'

    if "diet" in characteristics:
        diet = characteristics["diet"]
        output += f'<li class="animal-detail"><strong>Diet:</strong> {diet}</li>\n'

    if "locations" in animal_obj and len(animal_obj["locations"]) > 0:
        location = animal_obj["locations"]
        output += f'<li class="animal-detail"><strong>Location:</strong> {location[0]}</li>\n'

    if "type" in characteristics:
        animal_type = characteristics["type"]
        output += f'<li class="animal-detail"><strong>Type:</strong> {animal_type}</li>\n'

    if "color" in characteristics:
        animal_color = characteristics["color"]
        output += f'<li class="animal-detail"><strong>Color:</strong> {animal_color}</li>\n'

    if "weight" in characteristics:
        animal_weight = characteristics["weight"]
        output += f'<li class="animal-detail"><strong>Weight:</strong> {animal_weight}</li>\n'

    if "top_speed" in characteristics:
        animal_speed = characteristics["top_speed"]
        output += f'<li class="animal-detail"><strong>Top Speed:</strong> {animal_speed}</li>\n'

    if "skin_type" in characteristics:
        animal_skin_type = characteristics["skin_type"]
        output += f'<li class="animal-detail"><strong>Skin Type:</strong> {animal_skin_type}</li>\n'

    output += '</ul>\n'
    output += '</div>\n'
    output += '</li>\n'
    return output


def generate_animal_cards(animals):
    """Generate HTML cards for the given animals."""
    output = ""
    for animal in animals:
        output += serialize_animal(animal)
    return output


def new_html(animal_html):
    """Write the generated HTML to a file."""
    with open("animal.html", "w", encoding="utf-8") as animals:
        animals.write(animal_html)


def main():
    animals_data = load_data("animals_data.json")
    template_path = "animals_template.html"

    available_skin_types = skin_type(animals_data)
    selected_skin_type = get_user_skin_type(available_skin_types)

    filtered_animals = animal_by_skin_type(animals_data, selected_skin_type)
    animal_html = generate_animal_cards(filtered_animals)

    html_template = load_html(template_path)
    final_html = html_template.replace("__REPLACE_ANIMALS_INFO__", animal_html)
    new_html(final_html)

if __name__ == "__main__":
    main()