# 🗺️ Pakistan Route Planner

A powerful route planning application that finds the shortest path between Pakistani cities using **Dijkstra's Algorithm**. Features both **Streamlit** and **Flask** interfaces.

## 🌟 Features

- **Dijkstra's Algorithm**: Finds optimal shortest routes between any two cities
- **277 Pakistani Cities**: Complete coverage of major cities across Pakistan
- **Dual Interfaces**:
  - **Streamlit**: Modern, interactive web interface (http://localhost:8501)
  - **Flask**: Traditional HTML/CSS/JavaScript interface (http://localhost:5000)
- **Route Details**: View complete path, segment distances, and statistics
- **Graph Statistics**: See connection information and network metrics
- **Distance Calculations**: Haversine formula for accurate geographic distances

## 📋 Project Structure

```
.
├── streamlit_app.py                 # Streamlit frontend (recommended)
├── app.py                           # Flask backend
├── dijkstra_algorithm.py            # Core pathfinding algorithm
├── data_preparation.py              # Data cleaning and processing
├── pakistan_cities_cleaned.csv      # 277 Pakistani cities dataset
├── requirements.txt                 # Python dependencies
├── templates/                       # Flask HTML templates
│   └── index.html
└── static/                          # Flask static assets
    ├── style.css
    └── script.js
```

## 🚀 Quick Start

### Prerequisites
- Python 3.7+
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/pakistan-route-planner.git
   cd pakistan-route-planner
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

#### Option 1: Streamlit (Recommended)
```bash
streamlit run streamlit_app.py
```
Opens at: **http://localhost:8501**

#### Option 2: Flask
```bash
python app.py
```
Opens at: **http://localhost:5000**

#### Option 3: Test Algorithm Directly
```bash
python dijkstra_algorithm.py
```

## 💻 Usage

1. **Select Cities**: Choose starting and destination cities from dropdowns
2. **Calculate Route**: Click "Calculate Route" button
3. **View Results**: See:
   - Complete path with intermediate cities
   - Distance for each segment
   - Total distance
   - Number of hops and average segment distance

## 📊 Example Routes

- **Karachi → Lahore**: 1,045 km
- **Islamabad → Peshawar**: 142 km  
- **Quetta → Lahore**: 734 km

## 🔧 Technical Details

### Algorithm: Dijkstra's Shortest Path
- **Time Complexity**: O((V + E) log V)
- **Space Complexity**: O(V)
- **Implementation**: Min-heap based priority queue
- **Distance Metric**: Haversine formula (accurate for geographic coordinates)

### Data Statistics
- **Total Cities**: 277 Pakistani cities
- **Total Connections**: 7,750 edges
- **Distance Threshold**: 200 km (cities within this distance are connected)
- **Coordinate System**: WGS84 (Latitude/Longitude)

## 📦 Dependencies

- Flask 3.1.2
- Streamlit 1.52.1
- Pandas 2.3.3
- Flask-CORS 6.0.1
- Altair (for visualizations)
- NumPy (for calculations)

See `requirements.txt` for complete list.

## 📝 Files Description

| File | Purpose |
|------|---------|
| `streamlit_app.py` | Main Streamlit interface with city selection and route display |
| `app.py` | Flask backend with REST API endpoints |
| `dijkstra_algorithm.py` | Core algorithm implementation and CityGraph class |
| `data_preparation.py` | Data cleaning script for Pakistani cities extraction |
| `requirements.txt` | Python package dependencies |
| `pakistan_cities_cleaned.csv` | Cleaned dataset of 277 cities with coordinates |

## 🎯 API Endpoints (Flask)

- `GET /` - Serve main HTML page
- `GET /api/cities` - Get list of all cities
- `GET /api/graph-info` - Get graph statistics
- `POST /api/find-route` - Calculate route between two cities
- `GET /api/neighbors` - Get neighboring cities

## 🔄 How It Works

1. **Data Loading**: Loads 277 Pakistani cities from CSV
2. **Graph Building**: Creates adjacency list with cities within 200km distance
3. **User Input**: Accepts start and destination cities
4. **Pathfinding**: Applies Dijkstra's algorithm to find shortest path
5. **Results Display**: Shows complete route with distances and statistics

## 🚀 Performance

- **Graph Loading**: < 1 second
- **Route Calculation**: < 100ms for typical queries
- **Graph Size**: 277 vertices, 7,750 edges

## 🐛 Troubleshooting

### Port Already in Use
Kill existing processes:
```bash
taskkill /IM python.exe /F
```

### Module Not Found
```bash
pip install -r requirements.txt
```

### Streamlit Email Prompt
Create `.streamlit/config.toml`:
```toml
[client]
showErrorDetails = false

[logger]
level = "error"
```

## 📚 Documentation

- `README.md` - This file
- `FINAL_PROJECT_SUMMARY.md` - Comprehensive project overview
- `WORKING_SOLUTION.md` - Setup and troubleshooting guide
- `AI_PROMPTS_DOCUMENTATION.md` - AI assistance documentation

## 📄 License

MIT License - feel free to use this project for educational and commercial purposes.

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest improvements
- Submit pull requests
- Add more cities or features

---

**Happy Route Planning! 🗺️✨**
