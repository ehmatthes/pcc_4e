def get_scientific_name(genus, species, subspecies=""):
    """Return a neatly formatted scientific name."""
    scientific_name = f"{genus} {species}"
    if subspecies:
        scientific_name += f" {subspecies}"

    return scientific_name.capitalize()

grizzly = get_scientific_name("ursus", "arctos", "horribilis")
print(grizzly)

wolf = get_scientific_name("canis", "lupus")
print(wolf)
