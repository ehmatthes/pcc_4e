def build_animal(genus, species, population_size=None):
    """Return a dictionary of information about an animal."""
    animal = {"genus": genus, "species": species}
    if population_size is not None:
        animal["population size"] = population_size

    return animal

bear = build_animal("ursus", "arctos", population_size=200_000)
print(bear)
