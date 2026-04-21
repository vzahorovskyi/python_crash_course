def make_album(artist, title, song_num=None):
    album_dict = {"artist": artist, "title": title,}
    if song_num:
        album_dict["song_num"]= song_num
    return album_dict
        
while True:
    print("What is your favourite artist and album title? "
          "\nYou can quit any moment by pressing 'q'." 
         )
    artist = input("Favourite artist: ")
    if artist == 'q':
        break

    title = input("Favourite album title: ")
    if title == 'q':
        break

    test_result = make_album(artist, title)
    print(test_result)
    