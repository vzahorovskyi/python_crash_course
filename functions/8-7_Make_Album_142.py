def make_album(artist, title, song_num=None):
    album_dict = {"artist": artist, "title": title,}
    if song_num:
        album_dict["song_num"]= song_num
    return album_dict
        
test_return = make_album("test_art", "test_alb")
print(test_return)
test_return = make_album("tony anderson", title="heartland", song_num=7)
print(test_return)
test_return = make_album("apex twin", "selected works", song_num=10)
print(test_return)