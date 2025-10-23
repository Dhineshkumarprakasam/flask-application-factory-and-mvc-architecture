from flask import Flask, Blueprint, render_template, request, jsonify, url_for, redirect
from .. import db
from .. import models
product_bp = Blueprint("products",__name__,url_prefix='/products')

@product_bp.route("/display")
def display():
    products = models.Product.query.all()
    # Convert each product to a dictionary
    product_list = [
        {
            "id": p.id,
            "name": p.name,
            "price": p.price
        } for p in products
    ]
    return jsonify(product_list)

@product_bp.route("/add_product",methods=['POST'])
def add_product():
    if request.method=="POST":
        data = models.Product(name=request.form['name'],price=request.form['price'])
        db.session.add(data)
        db.session.commit()
        return redirect(url_for('main.home'))
    return redirect(url_for('main.home'))

