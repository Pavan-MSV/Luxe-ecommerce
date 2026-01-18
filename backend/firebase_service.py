import firebase_admin
from firebase_admin import credentials, firestore

db = None

def initialize_firebase():
    global db
    try:
        # Check if service account key exists
        if not firebase_admin._apps:
            cred = credentials.Certificate('serviceAccountKey.json')
            firebase_admin.initialize_app(cred)
        db = firestore.client()
        print("Firebase initialized successfully.")
    except Exception as e:
        print(f"Warning: Firebase initialization failed: {e}")
        print("Running in mock mode (orders will not be saved to database).")
        db = None

def place_order(order_data):
    if db:
        try:
            # Add timestamp
            order_data['createdAt'] = firestore.SERVER_TIMESTAMP
            _, ref = db.collection('orders').add(order_data)
            return {"success": True, "order_id": ref.id, "message": "Order saved to Firestore."}
        except Exception as e:
            return {"success": False, "error": str(e)}
    else:
        # Mock behavior
        import uuid
        mock_id = str(uuid.uuid4())
        print(f"Mock Order Placed: {order_data}")
        return {"success": True, "order_id": mock_id, "message": "Mock order placed (Database not connected)."}

def get_user_orders(uid):
    if db:
        try:
            orders_ref = db.collection('orders')
            query = orders_ref.where('customer.uid', '==', uid).order_by('createdAt', direction=firestore.Query.DESCENDING)
            docs = query.stream()
            orders = []
            for doc in docs:
                order = doc.to_dict()
                order['id'] = doc.id
                orders.append(order)
            return orders
        except Exception as e:
            print(f"Error fetching orders: {e}")
            return []
    else:
        return []

def get_products():
    return [
        {
            "id": 1, 
            "name": "Premium Wireless Headphones", 
            "price": 299.99, 
            "category": "Electronics",
            "image": "/images/headphones.png", 
            "description": "High fidelity sound with active noise cancelling and 30-hour battery life."
        },
        {
            "id": 2, 
            "name": "Smart Watch Series X", 
            "price": 399.99, 
            "category": "Electronics",
            "image": "/images/watch.png", 
            "description": "Stay connected with style. Features health tracking, GPS, and water resistance."
        },
        {
            "id": 3, 
            "name": "Ergonomic Office Chair", 
            "price": 150.00, 
            "category": "Furniture",
            "image": "/images/chair.png", 
            "description": "Work in comfort with adjustable lumbar support and breathable mesh."
        },
        {
            "id": 4, 
            "name": "Minimalist Desk Lamp", 
            "price": 45.00, 
            "category": "Furniture",
            "image": "/images/lamp.png", 
            "description": "Brighten your workspace with adjustable color temperature and brightness."
        },
        {
            "id": 5, 
            "name": "Leather Wallet", 
            "price": 85.00, 
            "category": "Accessories",
            "image": "/images/wallet.png", 
            "description": "Genuine leather, slim design with RFID protection."
        },
        {
            "id": 6, 
            "name": "Aviator Sunglasses", 
            "price": 120.00, 
            "category": "Accessories",
            "image": "/images/sunglasses.png", 
            "description": "UV protection with timeless style. Durable metal frame."
        }
    ]
