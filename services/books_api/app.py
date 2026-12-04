from flask import Flask, jsonify
app = Flask(__name__)
#Return the books from books.txt
@app.route('/api/books')
def get_books():
    books = []
    file = open("books.txt", "r")
    for line in file:
        books.append(line.strip())
    file.close()
    return jsonify(books), 200
#Health check endpoint
@app.route('/health')
def health():
    return jsonify({'status': 'healthy'}), 200
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
