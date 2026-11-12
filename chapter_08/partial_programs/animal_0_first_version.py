def build_animal(genus, species):
    """Return a dictionary of information about an animal."""
    animal = {"genus": genus, "species": species}
    return animal

bear = build_animal("ursus", "arctos")
print(bear)
