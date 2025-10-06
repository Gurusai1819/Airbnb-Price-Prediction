import os
import shutil

# Create templates folder
os.makedirs('templates', exist_ok=True)

# If you have index.html in the main folder, move it
if os.path.exists('index.html'):
    shutil.move('index.html', 'templates/index.html')
    print("✅ Moved index.html to templates folder")
else:
    # Create the file in templates folder
    html_content = '''<!DOCTYPE html>
<html>
<head>
    <title>Airbnb Price Predictor</title>
</head>
<body>
    <h1>Airbnb Price Predictor</h1>
    <p>Enter your listing details:</p>
    
    <form id="predictionForm">
        <label>City:</label>
        <select name="city">
            <option value="new_york">New York</option>
            <option value="london">London</option>
        </select>
        <br><br>
        
        <label>Room Type:</label>
        <select name="room_type">
            <option value="Entire home/apt">Entire Home</option>
            <option value="Private room">Private Room</option>
        </select>
        <br><br>
        
        <label>Guests:</label>
        <input type="number" name="accommodates" value="2">
        <br><br>
        
        <button type="submit">Predict Price</button>
    </form>
    
    <div id="result"></div>

    <script>
        document.getElementById('predictionForm').addEventListener('submit', async function(e) {
            e.preventDefault();
            const formData = new FormData(this);
            const data = {
                city: formData.get('city'),
                room_type: formData.get('room_type'),
                accommodates: parseInt(formData.get('accommodates'))
            };
            
            try {
                const response = await fetch('/api/predict', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify(data)
                });
                const result = await response.json();
                document.getElementById('result').innerHTML = 
                    '<h3>Predicted Price: $' + result.predicted_price + '</h3>';
            } catch (error) {
                document.getElementById('result').innerHTML = 
                    '<p style="color: red;">Error: ' + error.message + '</p>';
            }
        });
    </script>
</body>
</html>'''
    
    with open('templates/index.html', 'w') as f:
        f.write(html_content)
    print("✅ Created templates/index.html")

print("✅ Folder structure ready!")