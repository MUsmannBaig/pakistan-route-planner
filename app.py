from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from dijkstra_algorithm import CityGraph
import json

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Load city graph using cleaned data and Dijkstra algorithm
print("Initializing city graph...")
graph = CityGraph("pakistan_cities_cleaned.csv", threshold_km=200)
print("✓ City graph loaded successfully")

@app.route('/')
def index():
    """Serve the main page"""
    return render_template('index.html')

@app.route('/api/cities', methods=['GET'])
def get_cities():
    """Return list of all cities"""
    cities = sorted(graph.get_all_cities())
    return jsonify({"cities": cities})

@app.route('/api/neighbors', methods=['GET'])
def get_neighbors():
    """Get neighbors of a specific city"""
    city = request.args.get('city')
    if city not in graph.city_index:
        return jsonify({"error": "City not found"}), 404
    
    neighbors = graph.get_neighbors(city)
    return jsonify({"city": city, "neighbors": neighbors})

@app.route('/api/find-route', methods=['POST'])
def find_route():
    """Find shortest route between two cities using Dijkstra's algorithm"""
    data = request.get_json()
    start = data.get('start')
    end = data.get('end')
    
    if not start or not end:
        return jsonify({"error": "Start and end cities required"}), 400
    
    # Find route using Dijkstra's algorithm
    path, total_distance, distances = graph.dijkstra(start, end)
    
    if path is None:
        return jsonify({
            "error": f"No route found between {start} and {end}",
            "start": start,
            "end": end
        }), 404
    
    return jsonify({
        "start": start,
        "end": end,
        "path": path,
        "total_distance": round(total_distance, 2),
        "distances": [round(d, 2) for d in distances]
    })

@app.route('/api/graph-info', methods=['GET'])
def graph_info():
    """Get graph statistics"""
    info = graph.get_graph_info()
    return jsonify(info)

if __name__ == '__main__':
    print("Starting Flask server on http://localhost:5000")
    app.run(debug=False, port=5000, use_reloader=False)
