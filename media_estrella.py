from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import math

# Initialize the Flask application and enable CORS
app = Flask(__name__, static_folder='static')
CORS(app)

def koch_curve_points(order, size, x, y, angle):
    """
    Recursive function to generate points for a Koch curve segment.
    """
    if order == 0:
        end_x = x + size * math.cos(math.radians(angle))
        end_y = y + size * math.sin(math.radians(angle))
        return [{'start': (x, y), 'end': (end_x, end_y)}]
    else:
        instructions = []
        # The angles for the Koch curve are 0, +60, -120, +60
        # The recursion applies these angles.
        angles = [angle, angle + 60, angle - 120, angle + 60]
        
        current_x, current_y = x, y
        sub_size = size / 3
        
        for i in range(4):
            segments = koch_curve_points(order - 1, sub_size, current_x, current_y, angles[i])
            instructions.extend(segments)
            current_x, current_y = segments[-1]['end']
            
        return instructions

@app.route('/api/koch_sequence')
def api_koch_sequence():
    """
    Endpoint that returns the Koch sequence data as JSON.
    The client will use this data to draw the animation.
    """
    try:
        max_order = int(request.args.get('n', 3))
        if max_order > 6:
            max_order = 6
    except (ValueError, TypeError):
        max_order = 3
    
    # We generate a single sequence containing all stages from 0 to 'max_order'
    all_segments = []
    start_x = -250
    start_y = 0
    spacing = 250 + 50 # Spacing between the curves
    
    for i in range(max_order + 1):
        # Move the starting position for each stage in the sequence
        segments = koch_curve_points(i, 250, start_x + (i * spacing), start_y, 0)
        all_segments.extend(segments)
        
    return jsonify(all_segments)

@app.route('/')
def serve_frontend():
    """Serves the main HTML file for the application."""
    return send_from_directory(app.static_folder, 'index.html')

if __name__ == '__main__':
    app.run(debug=True)
