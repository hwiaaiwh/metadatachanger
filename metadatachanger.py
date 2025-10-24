from mutagen.easyid3 import EasyID3
import os

directory = os.getcwd()
songs = os.listdir(directory)
os.chdir(directory)

filtered_songs = []

def filter():
    while True:
        find_song = input("song name: ")
        for x in songs:
            if find_song.lower() in x.lower():
                filtered_songs.append(x)
        if filtered_songs == []:
            print("no")
        else:
            break

def index():
    while True:
        find_index = input("index: ")
        if find_index.isdigit() == True:
            i = int(find_index)
            return i
        else:
            return False

def finder(n):
    try:
        found_song = filtered_songs[n]
    except:
        print("no")
    else:
        return found_song

def name_extract(file):
    char1 = "-"
    char2 = "."
    return file[file.find(char1)+1:file.find(char2)].strip()

def main():
    while True:
        filter()
        if filtered_songs[-1] == filtered_songs[0]:
            song = filtered_songs[0]
        else:
            print(filtered_songs)
            num = index()
            if num == False:
                print("no")
                pass    
            song = finder(num)
            print(song)
        break
    metadata = EasyID3(song)
    print(metadata)
    f = metadata.keys()

    name = name_extract(song)
    artists = []
    artist = input("artists: ")
    while True:
        artists.append(artist)
        artist = input("artists: ")
        if artist == "":
            break
    artists = "/".join(artists)

    if "title" in f:
        m = input("update title? (y/n) ")
        if m == "y":
            metadata['title'] = name
    else:
        metadata.update({'title': [f'{name}']})
    if "artist" in f:
        m = input("update artists? (y/n) ")
        if m == "y":
            metadata['artist'] = artists
    else:
        metadata.update({'artist': [f'{artists}']})
    metadata.save()
    print(metadata)
    ending = input("press enter to exit...")

if __name__ == '__main__':
    main()