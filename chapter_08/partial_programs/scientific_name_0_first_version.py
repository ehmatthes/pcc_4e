def get_scientific_name(genus, species):
    """Return a neatly formatted scientific name."""
    scientific_name = f"{genus} {species}"
    return scientific_name.capitalize()

wolf = get_scientific_name("canis", "lupus")
print(wolf)
