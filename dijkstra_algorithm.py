"""
Phase 2: Algorithm Implementation
Implements Dijkstra's algorithm for finding the shortest path between cities
"""

import csv
import math
from collections import defaultdict
import heapq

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
        """Initialize graph from cleaned CSV file"""
        self.cities = []
        self.city_index = {}
        self.adj = defaultdict(list)
        self.threshold_km = threshold_km
        self.city_coords = {}
        self.load_cities(csv_file)
        self.build_graph()
    
    def load_cities(self, csv_file):
        """Load cities from cleaned CSV file"""
        print(f"Loading cities from {csv_file}...")
        with open(csv_file, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for idx, row in enumerate(reader):
                city_name = row['City']
                lat = float(row['Latitude'])
                lon = float(row['Longitude'])
                
                self.cities.append({
                    "name": city_name,
                    "lat": lat,
                    "lon": lon
                })
                self.city_index[city_name] = idx
                self.city_coords[city_name] = (lat, lon)
        
        print(f"Loaded {len(self.cities)} cities")
    
    def build_graph(self):
        """Build adjacency list based on distance threshold"""
        print(f"Building graph with threshold {self.threshold_km} km...")
        n = len(self.cities)
        edge_count = 0
        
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
                    edge_count += 1
        
        print(f"Built graph with {edge_count} edges")
    
    def dijkstra(self, start, end):
        """
        Find shortest path using Dijkstra's algorithm
        Returns: (path, total_distance) or (None, None) if no path exists
        """
        if start not in self.city_index or end not in self.city_index:
            return None, None
        
        # Distance from start to each node
        distances = {city["name"]: float('inf') for city in self.cities}
        distances[start] = 0
        
        # Track the previous node in optimal path
        previous = {city["name"]: None for city in self.cities}
        
        # Priority queue: (distance, city)
        pq = [(0, start)]
        visited = set()
        
        while pq:
            current_dist, current_city = heapq.heappop(pq)
            
            if current_city in visited:
                continue
            
            visited.add(current_city)
            
            # If we reached the destination
            if current_city == end:
                path = []
                node = end
                while node is not None:
                    path.append(node)
                    node = previous[node]
                path.reverse()
                
                # Calculate distances between consecutive cities
                distances_list = []
                for i in range(len(path) - 1):
                    for neighbor, dist in self.adj[path[i]]:
                        if neighbor == path[i + 1]:
                            distances_list.append(dist)
                            break
                
                return path, distances[end], distances_list
            
            # Check neighbors
            for neighbor, edge_dist in self.adj[current_city]:
                if neighbor not in visited:
                    new_dist = current_dist + edge_dist
                    
                    if new_dist < distances[neighbor]:
                        distances[neighbor] = new_dist
                        previous[neighbor] = current_city
                        heapq.heappush(pq, (new_dist, neighbor))
        
        # No path found
        return None, None, None
    
    def get_all_cities(self):
        """Return list of all city names"""
        return [city["name"] for city in self.cities]
    
    def get_neighbors(self, city_name):
        """Get neighboring cities and distances"""
        return self.adj.get(city_name, [])
    
    def get_graph_info(self):
        """Get information about the graph"""
        total_cities = len(self.cities)
        total_edges = sum(len(neighbors) for neighbors in self.adj.values()) // 2
        avg_degree = (2 * total_edges) / total_cities if total_cities > 0 else 0
        
        return {
            "total_cities": total_cities,
            "total_edges": total_edges,
            "average_degree": round(avg_degree, 2),
            "threshold_km": self.threshold_km
        }

# Test the implementation
if __name__ == "__main__":
    print("=" * 60)
    print("PHASE 2: ALGORITHM IMPLEMENTATION")
    print("=" * 60)
    
    graph = CityGraph("pakistan_cities_cleaned.csv", threshold_km=200)
    
    # Display graph info
    info = graph.get_graph_info()
    print(f"\nGraph Statistics:")
    print(f"  Total Cities: {info['total_cities']}")
    print(f"  Total Edges: {info['total_edges']}")
    print(f"  Average Degree: {info['average_degree']}")
    
    # Test Dijkstra with a few examples
    print("\n" + "=" * 60)
    print("Testing Dijkstra's Algorithm")
    print("=" * 60)
    
    test_cases = [
        ("Karachi", "Lahore"),
        ("Islamabad", "Peshawar"),
        ("Quetta", "Lahore")
    ]
    
    for start, end in test_cases:
        print(f"\nFinding route from {start} to {end}...")
        path, distance, edge_distances = graph.dijkstra(start, end)
        
        if path:
            print(f"✓ Path found!")
            print(f"  Route: {' → '.join(path)}")
            print(f"  Total Distance: {distance:.2f} km")
            print(f"  Segments: {edge_distances}")
        else:
            print(f"✗ No path found between {start} and {end}")
    
    print("\n" + "=" * 60)
    print("✓ PHASE 2 COMPLETE: Algorithm Implementation Successful!")
    print("=" * 60)
