import sqlite3
from flask import Flask, request, render_template, session

app = Flask(__name__, static_url_path='/static')
app.secret_key = "FelixPham"


# ==============================
# Trang chủ
# ==============================
@app.route('/')
def index():
    return render_template(
        'SearchWithCSSDataDBAddToCart.html',
        search_text="",
        products=[]
    )


# ==============================
# SEARCH DATA FROM DATABASE
# ==============================
@app.route('/searchData', methods=['POST'])
def search():
    search_text = request.form['searchInput']
    products = load_data_from_db(search_text)

    return render_template(
        'SearchWithCSSDataDBAddToCart.html',
        search_text=search_text,
        products=products
    )


def load_data_from_db(search_text):
    sqldbname = 'db/website.db'

    conn = sqlite3.connect(sqldbname)
    cursor = conn.cursor()

    if search_text != "":
        sqlcommand = """
            SELECT id, model, price, picture, details 
            FROM storages
            WHERE model LIKE ?
        """
        cursor.execute(sqlcommand, ('%' + search_text + '%',))
    else:
        cursor.execute("""
            SELECT id, model, price, picture, details 
            FROM storages
        """)

    data = cursor.fetchall()
    conn.close()

    return data


# ==============================
# ADD TO CART
# ==============================
@app.route("/cart/add", methods=["POST"])
def add_to_cart():

    sqldbname = 'db/website.db'

    product_id = request.form["product_id"]
    quantity = int(request.form["quantity"])

    connection = sqlite3.connect(sqldbname)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT model, price, picture, details 
        FROM storages WHERE id = ?
    """, (product_id,))

    product = cursor.fetchone()
    connection.close()

    if not product:
        return "Product not found!"

    product_dict = {
        "id": product_id,
        "name": product[0],
        "price": product[1],
        "quantity": quantity,
        "picture": product[2],
        "details": product[3]
    }

    cart = session.get("cart", [])

    # Check if product already exists
    found = False
    for item in cart:
        if item["id"] == product_id:
            item["quantity"] += quantity
            found = True
            break

    if not found:
        cart.append(product_dict)

    session["cart"] = cart

    return f"Product added! Now cart has {len(cart)} items."


# ==============================
# VIEW CART
# ==============================
@app.route("/viewcart", methods=["GET"])
def view_cart():
    current_cart = session.get("cart", [])
    return render_template("Cart.html", carts=current_cart)


# ==============================
# RUN APP
# ==============================
if __name__ == '__main__':
    app.run(debug=True)