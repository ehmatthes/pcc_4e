def make_album(artist, title, num_songs=None):
    """Build a dictionary containing information about an album."""
    album_dict = {
        "artist": artist.title(),
        "title": title.title(),
        }
    if num_songs is not None:
        album_dict["num_songs"] = num_songs
    return album_dict

album = make_album("Metallica", "Ride the Lightning")
print(album)

album = make_album("Beethoven", "Complete Piano Concertos")
print(album)

album = make_album("Willie Nelson", "Red Headed Stranger")
print(album)

album = make_album("Iron Maiden", "Piece of Mind", num_songs=8)
print(album)
