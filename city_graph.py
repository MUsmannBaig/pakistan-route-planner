import csv
import math

def haversine(lat1, lon1, lat2, lon2):
    """Calculate distance between two points using Haversine formula (km)"""
    R = 6371.0
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat/2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon/2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
    return R * c

class CityGraph:
    def __init__(self, csv_file, threshold_km=200):
        """Initialize graph from CSV file"""
        self.cities = []
        self.city_index = {}
        self.adj = {}
        self.threshold_km = threshold_km
        self.load_cities(csv_file)
        self.build_graph()
    
    def load_cities(self, csv_file):
        """Load cities from CSV file"""
        with open(csv_file, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for idx, row in enumerate(reader):
                city_name = row['city']
                self.cities.append({
                    "name": city_name,
                    "lat": float(row['lat']),
                    "lon": float(row['lon'])
                })
                self.city_index[city_name] = idx
                self.adj[city_name] = []
    
    def build_graph(self):
        """Build adjacency list based on distance threshold"""
        n = len(self.cities)
        for i in range(n):
            for j in range(i+1, n):
                dist = haversine(
                    self.cities[i]["lat"], self.cities[i]["lon"],
                    self.cities[j]["lat"], self.cities[j]["lon"]
                )
                if dist <= self.threshold_km:
                    city_i = self.cities[i]["name"]
                    city_j = self.cities[j]["name"]
                    self.adj[city_i].append((city_j, round(dist, 2)))
                    self.adj[city_j].append((city_i, round(dist, 2)))
    
    def get_all_cities(self):
        """Return list of all city names"""
        return [city["name"] for city in self.cities]
    
    def get_neighbors(self, city_name):
        """Get neighboring cities and distances"""
        return self.adj.get(city_name, [])
    
    def get_distance(self, city1, city2):
        """Get direct distance between two cities"""
        neighbors = self.get_neighbors(city1)
        for neighbor, dist in neighbors:
            if neighbor == city2:
                return dist
        return None

# Initialize graph
if __name__ == "__main__":
    graph = CityGraph("pakistan_cities.csv", threshold_km=200)
    cities = graph.get_all_cities()
    print(f"Total cities: {len(cities)}")
    print(f"Sample cities: {cities[:5]}")
    print(f"Neighbors of {cities[0]}: {graph.get_neighbors(cities[0])}")
