from flask import Flask, jsonify, request
import os

app = Flask(__name__)

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy"}), 200

@app.route('/calculate_total', methods=['GET'])
def calculate_total():
    """Flavors POS: Calculates final price after applying a percentage discount."""
    try:
        price = float(request.args.get('price', 0))
        discount_pct = float(request.args.get('discount', 0))
        
        # VALIDATION LOGIC ERROR: We check for negative discounts, 
        # but we forget to check if the discount is over 100%.
        if discount_pct < 0:
            return jsonify({"error": "Discount cannot be negative"}), 400
            
        final_price = price - (price * (discount_pct / 100))
        return jsonify({"final_price": final_price}), 200
        
    except ValueError:
        return jsonify({"error": "Invalid numerical input"}), 400

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port, debug=False) # nosec B104