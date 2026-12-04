from flask import Flask, jsonify
app = Flask(__name__)
readers = ["Ahlam Nasser", "Sara Ali"]
#Return the readers list
@app.route('/api/readers')
def get_readers():
    return jsonify(readers), 200
#Health check endpoint
@app.route('/health')
def health():
    return jsonify({'status': 'healthy'}), 200
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
