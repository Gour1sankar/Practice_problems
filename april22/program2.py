class Track:
    def __init__(self, title, artist, duration):
        self.title = title
        self.artist = artist
        
        m, s = map(int, duration.split(":"))
        self.seconds = m * 60 + s

    @property
    def formatted_duration(self):
        return f"{self.seconds//60}:{self.seconds%60:02d}"

    def __str__(self):
        return f"{self.title} by {self.artist} [{self.formatted_duration}]"


class Playlist:
    def __init__(self, name):
        self.name = name
        self.tracks = []
        self.total_seconds = 0  

    def add(self, track):
        self.tracks.append(track)
        self.total_seconds += track.seconds

    def remove(self, track):
        if track in self.tracks:
            self.tracks.remove(track)
            self.total_seconds -= track.seconds

    def total_duration(self):
        return f"{self.total_seconds//60}:{self.total_seconds%60:02d}"

    def longest_track(self):
        return max(self.tracks, key=lambda t: t.seconds)

    def shortest_track(self):
        return min(self.tracks, key=lambda t: t.seconds)

    def average_duration(self):
        avg = self.total_seconds // len(self.tracks)
        return f"{avg//60}:{avg%60:02d}"

    def tracks_under(self, sec):
        return [t.title for t in self.tracks if t.seconds < sec]

    def summary(self):
        return f"{self.name} | {len(self.tracks)} tracks | Total: {self.total_duration()} | Avg: {self.average_duration()}"
tracks = [
    Track("Blinding Lights", "The Weeknd", "3:20"),
    Track("Levitating", "Dua Lipa", "3:23"),
    Track("Stay", "Kid LAROI", "2:21"),
    Track("Peaches", "Justin Bieber", "3:18"),
    Track("Good 4 U", "Olivia Rodrigo", "2:58"),
]

playlist = Playlist("Evening Vibes")

for t in tracks:
    playlist.add(t)

print(tracks[0])
print(tracks[0].seconds)
print(playlist.total_duration())
print(playlist.longest_track())
print(playlist.shortest_track())
print(playlist.average_duration())
print(playlist.tracks_under(200))
print(playlist.summary())