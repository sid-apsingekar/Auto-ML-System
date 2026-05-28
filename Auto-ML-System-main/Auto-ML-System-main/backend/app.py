from flask import Flask, render_template, request, jsonify
import pandas as pd
from pipline import run_pipline
from flask_cors import CORS
app = Flask(__name__)
CORS(app)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    if 'file' not in request.files:
        return jsonify({
            'error': 'No file provided'
        }), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error' : 'Empty filename'}),400
    try:
        df = pd.read_csv(file)
        columns = df.columns.tolist()
        return jsonify({
            'columns': columns,
            'rows': len(df),
            'message': 'File uploaded successfully'
        }), 200
    except:
        return jsonify({'error': 'Invalid CSV file'}), 400

@app.route('/train', methods=['POST'])
def train():
    if 'file' not in request.files:
        return jsonify({
            'error': 'No file provided'
        }), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error' : 'Empty filename'}),400
    
    target_column = request.form.get('target_column') or request.json.get('target_column')
    if not target_column:
        return jsonify({'error': 'No target columns specified'}),400
    try:
        try:
            df = pd.read_csv(file)
        except:
            return jsonify({'error': 'Invalid CSV file'})
        if target_column not in df.columns.tolist():
            return jsonify({'error' : f'Target columns {target_column} not found in csv'}), 400
        
        result = run_pipline(df,target_column)
        return jsonify(result), 200
    
    except Exception as e :
        return jsonify({'error': str(e)}),500


if __name__ == '__main__':
    app.run(debug=True,port=5001)