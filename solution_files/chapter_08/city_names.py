def city_country(city, country):
    """Return a string like "Santiago, Chile"."""
    return f"{city}, {country}"

city = city_country("Santiago", "Chile")
print(city)

city = city_country("Ushuaia", "Argentina")
print(city)

city = city_country("Longyearbyen", "Svalbard")
print(city)
