from flask import Flask, render_template, request, redirect, url_for
from stockmaster import products, save_products

app = Flask(__name__)

@app.route("/")
def home():
    search_query = request.args.get("search", "")
    selected_category = request.args.get("category", "")

    filtered_products = []

    for product in products:
        if search_query.lower() in product["name"].lower():

            if selected_category == "" or product["category"] == selected_category:
                filtered_products.append(product)

    categories = []

    for product in products:
        if product["category"] not in categories:
            categories.append(product["category"])

    total_products = len(products)

    total_quantity = 0
    total_value = 0

    for product in products:
        total_quantity += product["quantity"]
        total_value += product["price"] * product["quantity"]

    return render_template(
        "index.html",
        title="StockMaster",
        products=filtered_products,
        total_products=total_products,
        total_quantity=total_quantity,
        total_value=total_value,
        search_query=search_query,
        categories=categories,
        selected_category=selected_category
    )
@app.route("/add", methods=["POST"])
def add_product():
    name = request.form["name"]
    price = int(request.form["price"])
    quantity = int(request.form["quantity"])
    category = request.form["category"]

    new_product = {
        "name": name,
        "price": price,
        "quantity": quantity,
        "category": category
    }

    products.append(new_product)
    save_products(products)

    return redirect(url_for("home"))

@app.route("/update", methods=["POST"])
def update_product():
    name = request.form["name"]
    quantity = int(request.form["quantity"])

    for product in products:
        if product["name"] == name:
            product["quantity"] = quantity
            save_products(products)
            break

    return redirect(url_for("home"))

@app.route("/remove", methods=["POST"])
def remove_product():
    name = request.form["name"]
    quantity = int(request.form["quantity"])

    for product in products:
        if product["name"] == name:

            if product["quantity"] >= quantity:
                product["quantity"] -= quantity
                save_products(products)

            break

    return redirect(url_for("home"))

@app.route("/delete", methods=["POST"])
def delete_product():
    name = request.form["name"]

    for product in products:
        if product["name"] == name:
            products.remove(product)
            save_products(products)
            break

    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)
    