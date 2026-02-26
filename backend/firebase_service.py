import os
import json
import firebase_admin
from firebase_admin import credentials, firestore

db = None

def initialize_firebase():
    global db
    try:
        if not firebase_admin._apps:
            # Prefer JSON provided via environment variable for deployments
            sa_json = os.environ.get('SERVICE_ACCOUNT_JSON')
            if sa_json:
                sa_dict = json.loads(sa_json)
                cred = credentials.Certificate(sa_dict)
            else:
                # Fallback to local file path (for local development)
                cred_path = os.environ.get('GOOGLE_APPLICATION_CREDENTIALS', 'serviceAccountKey.json')
                cred = credentials.Certificate(cred_path)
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
    # Sample catalog used by the frontend `/products` API.
    # Feel free to swap images or copy this into Firestore/Realtime DB later.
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
            "category": "Workspaces",
            "image": "/images/chair.png",
            "description": "Work in comfort with adjustable lumbar support and breathable mesh."
        },
        {
            "id": 4,
            "name": "Minimalist Desk Lamp",
            "price": 45.00,
            "category": "Workspaces",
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
        },
        {
            "id": 7,
            "name": "Marble Coffee Table",
            "price": 420.00,
            "category": "Living Room",
            "image": "https://images.unsplash.com/photo-1540573133985-87b6da6d54a9?auto=format&fit=crop&w=600&q=80",
            "description": "Sleek round coffee table with a natural marble top and matte black legs."
        },
        {
            "id": 8,
            "name": "Luxury Scented Candle Set",
            "price": 59.00,
            "category": "Home & Decor",
            "image": "https://images.unsplash.com/photo-1511910849309-0dffb8785148?auto=format&fit=crop&w=600&q=80",
            "description": "Set of three hand-poured candles with warm, calming fragrances."
        },
        {
            "id": 9,
            "name": "Signature Leather Backpack",
            "price": 249.00,
            "category": "Bags",
            "image": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?auto=format&fit=crop&w=600&q=80",
            "description": "Minimalist city backpack made from premium full‑grain leather."
        },
        {
            "id": 10,
            "name": "Ceramic Dinnerware Set (16‑piece)",
            "price": 189.00,
            "category": "Kitchen",
            "image": "https://images.unsplash.com/photo-1556912998-6e2b0b45a6a6?auto=format&fit=crop&w=600&q=80",
            "description": "Matte glazed stoneware set for four with a clean, modern profile."
        },
        {
            "id": 11,
            "name": "Luxe Linen Bedding Set",
            "price": 329.00,
            "category": "Bedroom",
            "image": "https://images.unsplash.com/photo-1505691723518-36a5ac3be353?auto=format&fit=crop&w=600&q=80",
            "description": "Breathable, stone‑washed linen duvet cover and pillowcase set."
        },
        {
            "id": 12,
            "name": "Studio Floor Lamp",
            "price": 199.00,
            "category": "Living Room",
            "image": "https://images.unsplash.com/photo-1519710164239-da123dc03ef4?auto=format&fit=crop&w=600&q=80",
            "description": "Tall tripod floor lamp with a soft diffused glow for cozy evenings."
        },
        {
            "id": 13,
            "name": "Wireless Earbuds Pro",
            "price": 149.00,
            "category": "Audio",
            "image": "https://images.unsplash.com/photo-1585386959984-a4155223f3f8?auto=format&fit=crop&w=600&q=80",
            "description": "Compact true wireless earbuds with adaptive noise cancellation."
        },
        {
            "id": 14,
            "name": "Studio Monitor Headphones",
            "price": 249.00,
            "category": "Audio",
            "image": "https://images.unsplash.com/photo-1517495306984-937f52f2b29d?auto=format&fit=crop&w=600&q=80",
            "description": "Reference-grade over‑ear headphones for music lovers and creators."
        },
        {
            "id": 15,
            "name": "Portable Bluetooth Speaker",
            "price": 129.00,
            "category": "Audio",
            "image": "https://images.unsplash.com/photo-1585386959984-a2771730740b?auto=format&fit=crop&w=600&q=80",
            "description": "Water-resistant speaker with deep bass and 12‑hour battery life."
        },
        {
            "id": 16,
            "name": "4K UltraWide Monitor",
            "price": 699.00,
            "category": "Electronics",
            "image": "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?auto=format&fit=crop&w=600&q=80",
            "description": "34‑inch curved display perfect for multitasking and creative work."
        },
        {
            "id": 17,
            "name": "Mechanical Keyboard RGB",
            "price": 159.00,
            "category": "Workspaces",
            "image": "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?auto=format&fit=crop&w=600&q=80",
            "description": "Hot‑swappable mechanical keyboard with customizable per‑key lighting."
        },
        {
            "id": 18,
            "name": "Wireless Ergonomic Mouse",
            "price": 79.00,
            "category": "Workspaces",
            "image": "https://images.unsplash.com/photo-1587825140708-dfaf72ae4b04?auto=format&fit=crop&w=600&q=80",
            "description": "Vertical mouse design to reduce wrist strain during long sessions."
        },
        {
            "id": 19,
            "name": "USB‑C Docking Station",
            "price": 139.00,
            "category": "Electronics",
            "image": "https://images.unsplash.com/photo-1516298773066-c48f8e9bd92b?auto=format&fit=crop&w=600&q=80",
            "description": "Single‑cable laptop dock with power delivery and dual 4K HDMI."
        },
        {
            "id": 20,
            "name": "Portable SSD 1TB",
            "price": 189.00,
            "category": "Electronics",
            "image": "https://images.unsplash.com/photo-1587829741301-dc798b83add3?auto=format&fit=crop&w=600&q=80",
            "description": "High‑speed NVMe SSD in a compact, travel‑friendly enclosure."
        },
        {
            "id": 21,
            "name": "Smart Home Hub",
            "price": 129.00,
            "category": "Smart Home",
            "image": "https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?auto=format&fit=crop&w=600&q=80",
            "description": "Control your lights, speakers, and scenes with a single hub."
        },
        {
            "id": 22,
            "name": "Smart LED Light Strip",
            "price": 49.00,
            "category": "Smart Home",
            "image": "https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?auto=format&fit=crop&w=600&q=80",
            "description": "Color‑changing LED strip with app and voice control."
        },
        {
            "id": 23,
            "name": "Gym Duffel Bag",
            "price": 119.00,
            "category": "Bags",
            "image": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?auto=format&fit=crop&w=600&q=80",
            "description": "Water‑resistant duffel with separate shoe compartment."
        },
        {
            "id": 24,
            "name": "Travel Packing Cube Set",
            "price": 49.00,
            "category": "Travel",
            "image": "https://images.unsplash.com/photo-1526779259212-939e64788e3c?auto=format&fit=crop&w=600&q=80",
            "description": "Organize your luggage with lightweight packing cubes."
        },
        {
            "id": 25,
            "name": "Hardshell Carry‑On Suitcase",
            "price": 259.00,
            "category": "Travel",
            "image": "https://images.unsplash.com/photo-1521292270410-a8c53642e9d0?auto=format&fit=crop&w=600&q=80",
            "description": "Durable spinner suitcase with TSA‑approved lock."
        },
        {
            "id": 26,
            "name": "Yoga Mat Pro",
            "price": 89.00,
            "category": "Fitness",
            "image": "https://images.unsplash.com/photo-1545205597-3d9d02c29597?auto=format&fit=crop&w=600&q=80",
            "description": "Non‑slip, extra‑thick yoga mat for studio or home practice."
        },
        {
            "id": 27,
            "name": "Adjustable Dumbbell Pair",
            "price": 349.00,
            "category": "Fitness",
            "image": "https://images.unsplash.com/photo-1579758629938-03607ccdbaba?auto=format&fit=crop&w=600&q=80",
            "description": "Space‑saving dumbbells with quick‑select weight adjustment."
        },
        {
            "id": 28,
            "name": "Foam Roller Set",
            "price": 59.00,
            "category": "Fitness",
            "image": "https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?auto=format&fit=crop&w=600&q=80",
            "description": "Deep‑tissue foam rollers for post‑workout recovery."
        },
        {
            "id": 29,
            "name": "Aroma Diffuser",
            "price": 69.00,
            "category": "Home & Decor",
            "image": "https://images.unsplash.com/photo-1511910849309-0dffb8785148?auto=format&fit=crop&w=600&q=80",
            "description": "Ultrasonic diffuser with soft ambient light and timer."
        },
        {
            "id": 30,
            "name": "Velvet Accent Chair",
            "price": 320.00,
            "category": "Living Room",
            "image": "https://images.unsplash.com/photo-1519710164239-da123dc03ef4?auto=format&fit=crop&w=600&q=80",
            "description": "Plush velvet chair with slim metal legs for a luxe corner."
        },
        {
            "id": 31,
            "name": "Minimal Wall Clock",
            "price": 79.00,
            "category": "Home & Decor",
            "image": "https://images.unsplash.com/photo-1505691723518-36a5ac3be353?auto=format&fit=crop&w=600&q=80",
            "description": "Silent sweeping clock with a clean, Scandinavian design."
        },
        {
            "id": 32,
            "name": "Cashmere Blend Throw",
            "price": 149.00,
            "category": "Bedroom",
            "image": "https://images.unsplash.com/photo-1505691723518-36a5ac3be353?auto=format&fit=crop&w=600&q=80",
            "description": "Oversized throw blanket for cozy evenings on the sofa or bed."
        },
        {
            "id": 33,
            "name": "Chef’s Knife 8‑inch",
            "price": 129.00,
            "category": "Kitchen",
            "image": "https://images.unsplash.com/photo-1546549032-9571cd6b27df?auto=format&fit=crop&w=600&q=80",
            "description": "Precision‑forged stainless steel chef’s knife with ergonomic handle."
        },
        {
            "id": 34,
            "name": "Cast Iron Skillet",
            "price": 99.00,
            "category": "Kitchen",
            "image": "https://images.unsplash.com/photo-1513104890138-7c749659a591?auto=format&fit=crop&w=600&q=80",
            "description": "Pre‑seasoned skillet ideal for searing, baking, and roasting."
        },
        {
            "id": 35,
            "name": "Cold Brew Coffee Maker",
            "price": 79.00,
            "category": "Kitchen",
            "image": "https://images.unsplash.com/photo-1511920170033-f8396924c348?auto=format&fit=crop&w=600&q=80",
            "description": "Glass cold brew system for smooth, low‑acid coffee at home."
        },
        {
            "id": 36,
            "name": "Barista Espresso Machine",
            "price": 549.00,
            "category": "Kitchen",
            "image": "https://images.unsplash.com/photo-1514432324607-a09d9b4aefdd?auto=format&fit=crop&w=600&q=80",
            "description": "Compact espresso machine with steam wand for latte art."
        },
        {
            "id": 37,
            "name": "Essential Skincare Set",
            "price": 139.00,
            "category": "Beauty",
            "image": "https://images.unsplash.com/photo-1514996937319-344454492b37?auto=format&fit=crop&w=600&q=80",
            "description": "Cleanser, serum, and moisturizer for an easy daily ritual."
        },
        {
            "id": 38,
            "name": "Vanity Organizer Tray",
            "price": 45.00,
            "category": "Beauty",
            "image": "https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?auto=format&fit=crop&w=600&q=80",
            "description": "Marble‑effect tray to display fragrances and jewelry."
        },
        {
            "id": 39,
            "name": "Kids Wooden Blocks Set",
            "price": 69.00,
            "category": "Kids",
            "image": "https://images.unsplash.com/photo-1582719478250-c89cae4dc85b?auto=format&fit=crop&w=600&q=80",
            "description": "Colorful wooden blocks to inspire creative building and play."
        },
        {
            "id": 40,
            "name": "Kids Teepee Play Tent",
            "price": 129.00,
            "category": "Kids",
            "image": "https://images.unsplash.com/photo-1523755231516-e43fd2e8dca5?auto=format&fit=crop&w=600&q=80",
            "description": "Cozy cotton teepee for reading corners and imaginative games."
        },
        {
            "id": 41,
            "name": "Outdoor String Lights",
            "price": 89.00,
            "category": "Outdoors",
            "image": "https://images.unsplash.com/photo-1507582020474-9a35b7c1a3a0?auto=format&fit=crop&w=600&q=80",
            "description": "Weather‑resistant Edison bulb string lights for patios and balconies."
        },
        {
            "id": 42,
            "name": "Folding Bistro Set",
            "price": 249.00,
            "category": "Outdoors",
            "image": "https://images.unsplash.com/photo-1505691723518-36a5ac3be353?auto=format&fit=crop&w=600&q=80",
            "description": "Compact outdoor table and chair set for small spaces."
        },
        {
            "id": 43,
            "name": "Insulated Stainless Bottle",
            "price": 39.00,
            "category": "Outdoors",
            "image": "https://images.unsplash.com/photo-1517256064527-09c73fc73e38?auto=format&fit=crop&w=600&q=80",
            "description": "Keeps drinks cold for 24 hours or hot for 12."
        },
        {
            "id": 44,
            "name": "Laptop Sleeve 14‑inch",
            "price": 59.00,
            "category": "Accessories",
            "image": "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?auto=format&fit=crop&w=600&q=80",
            "description": "Slim padded sleeve with magnetic closure and inner pocket."
        },
        {
            "id": 45,
            "name": "Card Holder Wallet",
            "price": 49.00,
            "category": "Accessories",
            "image": "https://images.unsplash.com/photo-1523287562758-66c7fc58967a?auto=format&fit=crop&w=600&q=80",
            "description": "Minimalist card holder for everyday essentials."
        },
        {
            "id": 46,
            "name": "Silk Sleep Mask",
            "price": 35.00,
            "category": "Bedroom",
            "image": "https://images.unsplash.com/photo-1540555700478-4be289fbecef?auto=format&fit=crop&w=600&q=80",
            "description": "Soft mulberry silk mask to block light and protect skin."
        },
        {
            "id": 47,
            "name": "Weighted Blanket 7kg",
            "price": 219.00,
            "category": "Bedroom",
            "image": "https://images.unsplash.com/photo-1499951360447-b19be8fe80f5?auto=format&fit=crop&w=600&q=80",
            "description": "Evenly distributed glass beads for a calming, hugged feeling."
        },
        {
            "id": 48,
            "name": "Desk Plant Set",
            "price": 59.00,
            "category": "Workspaces",
            "image": "https://images.unsplash.com/photo-1499951360447-b19be8fe80f5?auto=format&fit=crop&w=600&q=80",
            "description": "Two easy‑care plants in matte ceramic pots to freshen your desk."
        },
        {
            "id": 49,
            "name": "Cable Management Kit",
            "price": 35.00,
            "category": "Workspaces",
            "image": "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?auto=format&fit=crop&w=600&q=80",
            "description": "Clips, sleeves, and ties to keep your setup clean and minimal."
        },
        {
            "id": 50,
            "name": "Desk Shelf Riser",
            "price": 129.00,
            "category": "Workspaces",
            "image": "https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?auto=format&fit=crop&w=600&q=80",
            "description": "Wooden monitor riser with storage for a clutter‑free workspace."
        },
    ]
