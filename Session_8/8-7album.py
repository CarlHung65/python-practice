def make_album(singer,album,nums=None):
    if nums != None:
        album = {"singer":singer, "album_name":album, "total_song":nums}
    else:
        album = {"singer":singer, "album_name":album}  
    return album

while True:
    singer = input("Enter singer's name or 'q' to quit. ")
    
    if singer == "q":
        break

    album = input("Enter album's name or 'q' to quit. ")

    if album == "q":
        break

    nums = input("Enter album's total song number. ")

    if nums == "q":
        break
    else:
        result = make_album(singer,album,nums)
        print(result)