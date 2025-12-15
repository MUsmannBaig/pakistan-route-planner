"""
Phase 3: Creating the App Interface with Streamlit
A simple, interactive web app for finding shortest routes between Pakistani cities
using Dijkstra's algorithm.

AI Prompts Used:
1. "Create a Streamlit app with two dropdown selectors for city selection"
2. "How to display route results with distance in Streamlit"
3. "Best way to integrate Dijkstra algorithm with Streamlit interface"
"""

import streamlit as st
import pandas as pd
from dijkstra_algorithm import CityGraph
import time

# Page configuration
st.set_page_config(
    page_title="Pakistan Route Planner",
    page_icon="🗺️",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main {
        padding-top: 2rem;
    }
    .header-title {
        text-align: center;
        color: #667eea;
        margin-bottom: 1rem;
    }
    .result-box {
        background-color: #e8f5e9;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #4caf50;
        margin-top: 20px;
    }
    .distance-box {
        background-color: #fff9c4;
        padding: 15px;
        border-radius: 8px;
        border-left: 4px solid #fbc02d;
        margin-top: 15px;
        font-weight: bold;
        font-size: 18px;
    }
    .error-box {
        background-color: #ffebee;
        padding: 15px;
        border-radius: 8px;
        border-left: 4px solid #f44336;
        color: #c62828;
    }
    </style>
    """, unsafe_allow_html=True)

# Title and description
st.markdown("<h1 style='text-align: center; color: #667eea;'>🗺️ Pakistan Route Planner</h1>", 
            unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #666;'>Find the fastest route between Pakistani cities using Dijkstra's Algorithm</p>", 
            unsafe_allow_html=True)

st.divider()

# Initialize session state for caching the graph
@st.cache_resource
def load_graph():
    """Load the city graph (cached to avoid reloading)"""
    return CityGraph("pakistan_cities_cleaned.csv", threshold_km=200)

# Load the graph
with st.spinner("Loading city data..."):
    graph = load_graph()

# Get all cities sorted
all_cities = sorted(graph.get_all_cities())

# Create two columns for city selection
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📍 Starting City")
    start_city = st.selectbox(
        "Select starting city:",
        options=all_cities,
        key="start_city",
        label_visibility="collapsed"
    )

with col2:
    st.markdown("### 📍 Destination City")
    end_city = st.selectbox(
        "Select destination city:",
        options=all_cities,
        key="end_city",
        label_visibility="collapsed"
    )

st.divider()

# Find Route button
col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
with col_btn2:
    find_route_btn = st.button("🚀 Calculate Route", use_container_width=True, type="primary")

# Process route calculation
if find_route_btn:
    # Validation
    if start_city == end_city:
        st.markdown(
            "<div class='error-box'>❌ Starting and destination cities must be different!</div>",
            unsafe_allow_html=True
        )
    else:
        # Show loading spinner while calculating
        with st.spinner("🔍 Finding the shortest route..."):
            time.sleep(0.3)  # Simulate brief processing
            path, total_distance, segment_distances = graph.dijkstra(start_city, end_city)
        
        if path is None:
            st.markdown(
                "<div class='error-box'>❌ No route found between these cities within the 200 km connection threshold.</div>",
                unsafe_allow_html=True
            )
        else:
            # Display successful route
            st.markdown("<div class='result-box'>", unsafe_allow_html=True)
            
            st.markdown("### ✅ Route Found!")
            
            # Display the path with arrows
            path_display = " → ".join(path)
            st.markdown(f"**Route:** {path_display}")
            
            # Display detailed segments
            st.markdown("#### Route Segments:")
            
            for i in range(len(path) - 1):
                segment_info = f"{i+1}. {path[i]} → {path[i+1]}: **{segment_distances[i]} km**"
                st.markdown(segment_info)
            
            st.markdown("</div>", unsafe_allow_html=True)
            
            # Display total distance in highlight box
            st.markdown(
                f"""
                <div class='distance-box'>
                    📏 Total Distance: {total_distance:.2f} km
                </div>
                """,
                unsafe_allow_html=True
            )
            
            # Display route statistics
            st.markdown("#### Route Statistics:")
            stats_col1, stats_col2, stats_col3 = st.columns(3)
            
            with stats_col1:
                st.metric("Number of Hops", len(path) - 1)
            
            with stats_col2:
                avg_segment = total_distance / (len(path) - 1)
                st.metric("Average Segment", f"{avg_segment:.1f} km")
            
            with stats_col3:
                st.metric("Cities Visited", len(path))

st.divider()

# Sidebar with information
with st.sidebar:
    st.markdown("### 📊 Graph Information")
    info = graph.get_graph_info()
    
    st.markdown(f"""
    **Total Cities:** {info['total_cities']}
    
    **Total Connections:** {info['total_edges']}
    
    **Distance Threshold:** {info['threshold_km']} km
    
    **Average Connections per City:** {info['average_degree']:.1f}
    """)
    
    st.divider()
    
    st.markdown("### 📚 How It Works")
    st.markdown("""
    1. **Select two cities** from the dropdowns
    2. **Click "Calculate Route"**
    3. **View the shortest path** with distances
    
    The app uses **Dijkstra's Algorithm** to find the optimal route between any two Pakistani cities.
    """)
    
    st.divider()
    
    st.markdown("### 🎯 Example Routes")
    st.markdown("""
    - **Karachi → Lahore:** 1,045 km
    - **Islamabad → Peshawar:** 142 km
    - **Quetta → Lahore:** 734 km
    """)

st.divider()

# Footer
st.markdown(
    "<p style='text-align: center; color: #999; font-size: 12px;'>Pakistan Route Planner | Phase 3: App Interface | Powered by Streamlit & Dijkstra's Algorithm</p>",
    unsafe_allow_html=True
)
