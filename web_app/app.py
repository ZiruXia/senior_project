from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import os
import uuid
import sqlite3
from datetime import datetime
import json

# Create Flask app
app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Change this in production

# Configuration
UPLOAD_FOLDER = 'uploads'
RESULT_FOLDER = 'results'
DATABASE = 'database.db'

# Create necessary directories
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULT_FOLDER, exist_ok=True)

# Initialize database
def init_db():
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS analyses
                 (id TEXT PRIMARY KEY, filename TEXT, upload_time TEXT, result_path TEXT, prediction TEXT, confidence REAL)''')
    conn.commit()
    conn.close()

# Home page
@app.route('/')
def index():
    return render_template('index.html')

# Upload page
@app.route('/upload')
def upload():
    return render_template('upload.html')

# Handle file upload and analysis
@app.route('/analyze', methods=['POST'])
def analyze():
    if 'apk_file' not in request.files:
        flash('No file selected')
        return redirect(request.url)
    
    file = request.files['apk_file']
    
    if file.filename == '':
        flash('No file selected')
        return redirect(request.url)
    
    if file and file.filename.endswith('.apk'):
        # Generate unique ID for this analysis
        analysis_id = str(uuid.uuid4())
        
        # Save uploaded file
        filename = f"{analysis_id}_{file.filename}"
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        file.save(filepath)
        
        # Simulate analysis (in a real app, you would call your analysis functions here)
        result = simulate_analysis(filepath)
        
        # Save result to JSON file
        result_filename = f"{analysis_id}_result.json"
        result_path = os.path.join(RESULT_FOLDER, result_filename)
        with open(result_path, 'w') as f:
            json.dump(result, f)
        
        # Save to database
        conn = sqlite3.connect(DATABASE)
        c = conn.cursor()
        c.execute("INSERT INTO analyses (id, filename, upload_time, result_path, prediction, confidence) VALUES (?, ?, ?, ?, ?, ?)",
                  (analysis_id, file.filename, datetime.now().isoformat(), result_path, result['prediction'], result['confidence']))
        conn.commit()
        conn.close()
        
        # Redirect to results page
        return redirect(url_for('results', analysis_id=analysis_id))
    
    else:
        flash('Invalid file format. Please upload an APK file.')
        return redirect(url_for('upload'))

# Results page
@app.route('/results/<analysis_id>')
def results(analysis_id):
    # Get analysis from database
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute("SELECT * FROM analyses WHERE id=?", (analysis_id,))
    row = c.fetchone()
    conn.close()
    
    if row:
        # Load result data
        with open(row[3], 'r') as f:
            result_data = json.load(f)
        
        return render_template('results.html', analysis_id=analysis_id, result=result_data)
    else:
        flash('Analysis not found')
        return redirect(url_for('index'))

# History page
@app.route('/history')
def history():
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute("SELECT * FROM analyses ORDER BY upload_time DESC")
    rows = c.fetchall()
    conn.close()
    
    analyses = []
    for row in rows:
        analyses.append({
            'id': row[0],
            'filename': row[1],
            'upload_time': row[2],
            'prediction': row[4],
            'confidence': row[5]
        })
    
    return render_template('history.html', analyses=analyses)

# API endpoint to get analysis result
@app.route('/api/result/<analysis_id>')
def api_result(analysis_id):
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute("SELECT * FROM analyses WHERE id=?", (analysis_id,))
    row = c.fetchone()
    conn.close()
    
    if row:
        with open(row[3], 'r') as f:
            result_data = json.load(f)
        return jsonify(result_data)
    else:
        return jsonify({'error': 'Analysis not found'}), 404

# Simulate analysis (replace with actual analysis in real implementation)
def simulate_analysis(filepath):
    # This is a mock analysis function
    # In a real implementation, you would call your actual analysis code here
    
    # Mock result data
    result = {
        'prediction': 'Benign',
        'confidence': 0.95,
        'static_features': {
            'permissions': [
                'android.permission.INTERNET',
                'android.permission.ACCESS_NETWORK_STATE',
                'android.permission.WRITE_EXTERNAL_STORAGE'
            ],
            'apis': [
                'Landroid/net/ConnectivityManager',
                'Landroid/os/Environment',
                'Landroid/content/Intent'
            ],
            'urls': [
                'https://example.com/api',
                'http://cdn.example.com/data'
            ],
            'components': {
                'activities': ['com.example.MainActivity'],
                'services': ['com.example.BackgroundService'],
                'receivers': ['com.example.BootReceiver'],
                'providers': []
            }
        },
        'llm_analysis': {
            'summary': 'This application appears to be a legitimate utility app with standard permissions for network connectivity and storage access. No suspicious behaviors were detected in the static analysis.'
        },
        'recommendations': [
            'Regularly review app permissions in device settings',
            'Keep the app updated to the latest version',
            'Use reputable antivirus software for ongoing protection'
        ]
    }
    
    return result

if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)