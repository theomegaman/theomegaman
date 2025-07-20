import vlc
import time

stations = {
    '60s': 'http://usa9.fastcast4u.com/proxy/jamz?mp=/1',
    '70s': 'http://usa9.fastcast4u.com/proxy/jamz?mp=/1',
    '80s': 'http://usa9.fastcast4u.com/proxy/jamz?mp=/1',
    '90s': 'http://usa9.fastcast4u.com/proxy/jamz?mp=/1'
}

# Create a VLC instance
instance = vlc.Instance('--no-xlib')

# Create a media player
player = instance.media_player_new()

while True:
    print("Available stations: 60s, 70s, 80s, 90s")
    station = input("Enter a station: ")
    if station in stations:
        # Set the media
        media = instance.media_new(stations[station])

        # Set the media to the player
        player.set_media(media)

        # Play the media
        player.play()

        # Wait for the media to finish playing
        while True:
            time.sleep(1)
    else:
        print("Invalid station")
