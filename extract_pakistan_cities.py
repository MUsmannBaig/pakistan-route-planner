import csv

# Extract Pakistani cities from world cities dataset
pakistan_cities = []

with open("simplemaps_worldcities_basicv1.901/worldcities.csv", newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        if row['country'] == 'Pakistan':
            pakistan_cities.append({
                "city": row['city'],
                "lat": float(row['lat']),
                "lon": float(row['lng']),
                "country": row['country'],
                "population": row['population'] if row['population'] else 0
            })

# Save to new CSV
with open("pakistan_cities.csv", 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=['city', 'lat', 'lon', 'country', 'population'])
    writer.writeheader()
    writer.writerows(pakistan_cities)

print(f"Extracted {len(pakistan_cities)} cities from Pakistan")
print("Saved to pakistan_cities.csv")
