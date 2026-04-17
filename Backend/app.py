from flask import Flask, request, jsonify
from flask_cors import CORS
from utils.float_analysis import analyze_operation
from utils.graph_data import generate_error_data

app = Flask(__name__)
CORS(app)

# 🔹 Route 1: Analyze floating point error
@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.json

    a = float(data.get('a'))
    b = float(data.get('b'))
    operation = data.get('operation')

    result = analyze_operation(a, b, operation)

    return jsonify(result)


# 🔹 Route 2: Error accumulation
@app.route('/accumulate', methods=['POST'])
def accumulate():
    data = request.json

    value = float(data.get('value'))
    iterations = int(data.get('iterations'))

    result = generate_error_data(value, iterations)

    return jsonify(result)


if __name__ == '__main__':
    app.run(debug=True)