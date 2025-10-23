from flask import Flask, Blueprint, render_template, request, jsonify, url_for, redirect
from .. import db
from .. import models
order_bp = Blueprint("orders",__name__,url_prefix='/orders')

@order_bp.route("/display")
def display():
    orders = models.Order.query.all()
    lis = [
        {
            "id":o.id,
            "product_id":o.product_id,
            "quantity":o.quantity
        } for o in orders
    ]

    return jsonify(lis)


@order_bp.route("/add_order",methods=['POST'])
def add_order():
    if request.method=="POST":
        data = models.Order(product_id=request.form['pid'],quantity=request.form['quantity'])
        db.session.add(data)
        db.session.commit()
        return redirect(url_for('main.home'))
    return redirect(url_for('main.home'))

