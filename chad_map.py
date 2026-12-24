import folium

# Cities of Chad (latitude, longitude)
cities = {
    "N'Djamena": (12.1342, 15.0557),
    "Moundou": (8.5667, 16.0833),
    "Sarh": (9.15, 18.39),
    "Abéché": (13.83, 20.83),
    "Doba": (8.65, 16.85)
}

# Map centred on Chad
tchad_map = folium.Map(location=[15.4542, 18.7322], zoom_start=6)

# One marker per city
for city, coord in cities.items():
    folium.Marker(location=coord, popup=city).add_to(tchad_map)

# Save as a web page
tchad_map.save('tchad_map.html')
