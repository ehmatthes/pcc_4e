def make_album(artist, title):
    """Build a dictionary containing information about an album."""
    album_dict = {
        "artist": artist,
        "title": title,
        }
    return album_dict

album = make_album("Metallica", "Ride the Lightning")
print(album)

album = make_album("Beethoven", "Complete Piano Concertos")
print(album)

album = make_album("Willie Nelson", "Red Headed Stranger")
print(album)
