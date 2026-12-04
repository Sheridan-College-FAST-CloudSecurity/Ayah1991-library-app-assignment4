from flask import Flask, jsonify
app = Flask(__name__)
staff = ["Rayan Ahmed", "Elan Amra"]
#Return the staff list
@app.route('/api/staff')
def get_staff():
    return jsonify(staff), 200
#Health check endpoint
@app.route('/health')
def health():
    return jsonify({'status': 'healthy'}), 200
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
