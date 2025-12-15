# Pakistan Route Planner

A practical web application that finds the fastest routes between Pakistani cities using **Dijkstra's shortest path algorithm** applied to a real-world geographic dataset.

## Project Overview

This project demonstrates how to:
- **Clean and prepare** real-world geographic data (277 Pakistani cities)
- **Build graph data structures** using city coordinates and distance thresholds
- **Implement Dijkstra's algorithm** for finding optimal routes
- **Deploy a web interface** for user-friendly route planning

## Project Structure

```
├── data_preparation.py          # Phase 1: Data cleanup and filtering
├── dijkstra_algorithm.py        # Phase 2: Dijkstra's algorithm implementation
├── app.py                       # Flask backend server
├── templates/
│   └── index.html              # Web interface
├── static/
│   ├── style.css               # Styling
│   └── script.js               # Frontend logic
├── pakistan_cities_cleaned.csv  # Cleaned dataset (277 cities)
└── simplemaps_worldcities_basicv1.901/
    └── worldcities.csv         # Source dataset (48,059 cities)
```

## Installation & Setup

### 1. Install Required Dependencies

```powershell
pip install pandas flask
```

### 2. Prepare Data (Phase 1)

Run the data preparation script to clean the world cities dataset:

```powershell
cd c:\Users\admin\Desktop\Algo
python data_preparation.py
```

**Output:**
- Filters 48,059 world cities down to 277 Pakistani cities
- Extracts: City Name, Latitude, Longitude
- Removes duplicates and validates coordinates
- Saves cleaned data to `pakistan_cities_cleaned.csv`

### 3. Test the Algorithm (Phase 2)

Test Dijkstra's algorithm with sample routes:

```powershell
python dijkstra_algorithm.py
```

**Output:**
- Loads 277 cities
- Builds graph with 7,750 edges (distance threshold: 200 km)
- Tests 3 example routes (Karachi→Lahore, Islamabad→Peshawar, Quetta→Lahore)
- Shows path and total distance for each route

## Running the Application

### Start the Flask Server

```powershell
python app.py
```

You'll see:
```
Initializing city graph...
✓ City graph loaded successfully
Starting Flask server on http://localhost:5000
```

### Open in Browser

Navigate to: **http://localhost:5000**

### Using the Route Planner

1. Select a **Starting City** from the dropdown
2. Select a **Destination City** from the dropdown
3. Click **Find Route**
4. View the optimal path with:
   - Sequence of cities
   - Distance between each segment
   - Total distance in kilometers

## Algorithm Details

### Dijkstra's Algorithm

**Implementation:** `dijkstra_algorithm.py`

- **Time Complexity:** O((V + E) log V) using min-heap
- **Space Complexity:** O(V)
- **Features:**
  - Finds the shortest path between any two cities
  - Handles disconnected graph (returns error if no path exists)
  - Returns both the path and intermediate distances

### Graph Construction

- **Vertices:** 277 Pakistani cities
- **Edges:** 7,750 edges
- **Edge Weight:** Haversine distance (km) between cities
- **Connectivity:** Cities within 200 km are connected

### Data Source

- **World Cities Dataset:** 48,059 cities globally
- **Filtered to:** Pakistan only (277 cities)
- **Coordinates:** WGS84 (Latitude/Longitude)

## Example Routes

The system can find routes like:

```
Karachi → Lahore: 1045.03 km
  1. Karachi
  2. Sehwan (193.16 km)
  3. Thari Mir Wah (103.2 km)
  4. Mirpur Mathelo (139.81 km)
  5. Liaquatpur (172.13 km)
  6. Gahi Mammar (132.21 km)
  7. Sahiwal (150.92 km)
  8. Lahore (153.6 km)

Islamabad → Peshawar: 142.72 km
  Direct connection in 1 hop

Quetta → Lahore: 734.75 km
  Via Ziarat, Zhob, Mankera, Faisalabad
```

## API Endpoints

### `GET /api/cities`
Returns list of all 277 Pakistani cities (sorted alphabetically)

### `POST /api/find-route`
Finds shortest route between two cities

**Request:**
```json
{
  "start": "Karachi",
  "end": "Lahore"
}
```

**Response:**
```json
{
  "start": "Karachi",
  "end": "Lahore",
  "path": ["Karachi", "Sehwan", "Thari Mir Wah", ...],
  "total_distance": 1045.03,
  "distances": [193.16, 103.2, 139.81, ...]
}
```

### `GET /api/graph-info`
Returns graph statistics

**Response:**
```json
{
  "total_cities": 277,
  "total_edges": 7750,
  "average_degree": 55.96,
  "threshold_km": 200
}
```

## Technical Stack

- **Backend:** Python, Flask
- **Frontend:** HTML5, CSS3, JavaScript (Vanilla)
- **Algorithm:** Dijkstra's Shortest Path Algorithm
- **Data Processing:** Pandas
- **Geographic Calculation:** Haversine Formula

## Performance

- **Graph Loading:** ~1 second (277 cities)
- **Route Finding:** <100ms for average routes
- **Web Interface:** Responsive and lightweight

## Troubleshooting

### "ModuleNotFoundError: No module named 'pandas'"
```powershell
pip install pandas
```

### "ModuleNotFoundError: No module named 'flask'"
```powershell
pip install flask
```

### No route found between cities
- The cities might be too far apart (beyond 200 km threshold)
- The graph connectivity is limited by the distance threshold
- Try using cities closer to each other

## Future Enhancements

- Add more distance metrics (straight line, time-based)
- Implement A* algorithm for faster pathfinding
- Add intermediate waypoints
- Visualize routes on a map
- Store and display route history
- Multi-language support

## License

This project uses the SimpleMaps World Cities dataset.

## Author

Created for educational purposes to demonstrate:
- Data cleaning and preparation
- Graph theory and algorithms
- Web application development
- Real-world problem solving

---

**Ready to find your route? Start the server and explore!** 🗺️
