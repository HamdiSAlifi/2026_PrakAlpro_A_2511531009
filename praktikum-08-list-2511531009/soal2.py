playlist = ["Lagu A", "Lagu B", "Lagu C", "Lagu D"]
playlist.append("Lagu E")
playlist.insert(1, "Lagu F")
played = playlist.pop(0)
playlist.remove("Lagu C")
print(playlist)
print(played)