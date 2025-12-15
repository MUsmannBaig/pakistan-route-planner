// Load cities when page loads
document.addEventListener('DOMContentLoaded', async () => {
    try {
        const response = await fetch('/api/cities');
        const data = await response.json();
        
        // Populate dropdowns with cities
        const startSelect = document.getElementById('start-city');
        const endSelect = document.getElementById('end-city');
        
        data.cities.forEach(city => {
            const option1 = document.createElement('option');
            option1.value = city;
            option1.textContent = city;
            startSelect.appendChild(option1);
            
            const option2 = document.createElement('option');
            option2.value = city;
            option2.textContent = city;
            endSelect.appendChild(option2);
        });
        
        // Load and display graph info
        const infoResponse = await fetch('/api/graph-info');
        const infoData = await infoResponse.json();
        console.log('Graph Statistics:', infoData);
        
    } catch (error) {
        console.error('Error loading cities:', error);
        showError('Failed to load cities');
    }
});

// Find route button click handler
document.getElementById('find-route-btn').addEventListener('click', async () => {
    const startCity = document.getElementById('start-city').value;
    const endCity = document.getElementById('end-city').value;
    
    // Validation
    if (!startCity || !endCity) {
        showError('Please select both starting and destination cities');
        return;
    }
    
    if (startCity === endCity) {
        showError('Starting and destination cities must be different');
        return;
    }
    
    // Show loading state
    showLoading(true);
    
    try {
        // Call the backend to find route using Dijkstra's algorithm
        const response = await fetch('/api/find-route', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                start: startCity,
                end: endCity
            })
        });
        
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.error || 'Failed to find route');
        }
        
        displayRoute(data);
        
    } catch (error) {
        console.error('Error finding route:', error);
        showError(error.message || 'Error finding route. Please try again.');
    } finally {
        showLoading(false);
    }
});

// Display the found route
function displayRoute(data) {
    const resultDiv = document.getElementById('route-result');
    const detailsDiv = document.getElementById('route-details');
    const errorDiv = document.getElementById('error-message');
    
    errorDiv.classList.add('hidden');
    
    let html = `<div class="route-header">
        <strong>📍 Route from ${data.start} to ${data.end}</strong>
    </div>`;
    
    if (data.path && data.path.length > 0) {
        html += '<div class="route-steps">';
        
        data.path.forEach((city, index) => {
            html += `<div class="route-step">
                <span class="step-number">${index + 1}</span>
                <span class="city-name">${city}</span>`;
            
            if (index < data.path.length - 1) {
                const distance = data.distances[index];
                html += `<span class="distance-badge">${distance} km</span>`;
            }
            
            if (index < data.path.length - 1) {
                html += '<span class="arrow">→</span>';
            }
            
            html += `</div>`;
        });
        
        html += '</div>';
        
        if (data.total_distance) {
            html += `<div class="total-distance">
                <strong>Total Distance:</strong> <span>${data.total_distance} km</span>
            </div>`;
        }
    } else {
        html = '<p>No route found between these cities.</p>';
    }
    
    detailsDiv.innerHTML = html;
    resultDiv.classList.remove('hidden');
}

// Show error message
function showError(message) {
    const errorDiv = document.getElementById('error-message');
    const resultDiv = document.getElementById('route-result');
    
    resultDiv.classList.add('hidden');
    document.getElementById('error-text').textContent = '❌ ' + message;
    errorDiv.classList.remove('hidden');
}

// Show/hide loading state
function showLoading(isLoading) {
    const loadingDiv = document.getElementById('loading');
    const resultDiv = document.getElementById('route-result');
    const errorDiv = document.getElementById('error-message');
    
    if (isLoading) {
        loadingDiv.classList.remove('hidden');
        resultDiv.classList.add('hidden');
        errorDiv.classList.add('hidden');
    } else {
        loadingDiv.classList.add('hidden');
    }
}
