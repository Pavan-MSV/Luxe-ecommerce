from flask import Flask, jsonify, request
from flask_cors import CORS
from firebase_service import initialize_firebase, get_products

app = Flask(__name__)
CORS(app) # Enable CORS for frontend requests

# Initialize Firebase
initialize_firebase()

@app.route('/')
def hello():
    return jsonify({"message": "E-commerce Backend is working!"})

@app.route('/api/products', methods=['GET'])
def products():
    return jsonify(get_products())

@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.json
    message = data.get('message', '').lower()
    
    # Simple Rule-based Bot
    products = get_products()
    
    if "headphones" in message:
        return jsonify({"response": "We have the Premium Wireless Headphones available for $299.99. Would you like to add them to your cart?"})
    elif "watch" in message or "time" in message:
        return jsonify({"response": "Our Smart Watch Series X is a customer favorite at $399.99."})
    elif "shipping" in message:
        return jsonify({"response": "We offer free shipping on all orders over $500!"})
    elif "hello" in message or "hi" in message:
        return jsonify({"response": "Hello! How can I help you find the perfect item today?"})
    else:
        return jsonify({"response": "I'm a simple bot. Ask me about headphones, watches, or shipping!"})

@app.route('/api/orders', methods=['POST'])
def create_order():
    data = request.json
    # Basic validation
    if not data or 'items' not in data or 'total' not in data:
        return jsonify({"error": "Invalid order data"}), 400
    
    from firebase_service import place_order
    result = place_order(data)
    return jsonify(result)

@app.route('/api/orders/<uid>', methods=['GET'])
def user_orders(uid):
    from firebase_service import get_user_orders
    orders = get_user_orders(uid)
    return jsonify(orders)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
