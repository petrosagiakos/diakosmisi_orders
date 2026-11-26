from app.src import api
from flask import render_template, jsonify, request, redirect, url_for
import requests
from app import db
from app.models import Customers, Orders, OrderRows
import json

import datetime, json

""" Pages Routes """
@api.route("/")
def index():
    return render_template('index.html')



""" CUSTOMER ROUTES """

@api.route("/customers", methods=["POST"])
def create_customer():

    data = request.get_json()
    try:
        #print(type(data_json))
        #data = json.load(data_json)
        customer = Customers(data["name"],data["afm"],data["phone1"],data["phone2"],data["email"],data["address"])
        customer.store()
        return jsonify({"ok":"created"}), 201
    except:
        return jsonify({"code":"invalid request"
            }), 412

@api.route("/customers/<int:id>", methods=["PATCH"])
def update_customer(id):

    data = request.get_json()
    
    try:
        name =None
        afm = None
        phone1 = None
        phone2 = None
        email = None
        address = None
        if "name" in data:
            name=data['name']
        if "afm" in data:
            afm=data['afm']
        if "phone1" in data:
            phone1=data['phone1']
        if "phone2" in data:
            phone2=data['phone2']
        if "email" in data: 
            email=data['email']
        if "address" in data:
            address=data["address"]
        customer = Customers.patch_customer(id=id,name=name,afm=afm,phone1=phone1,phone2=phone2,email=email,address=address)
        
        return jsonify({"ok":"updated",
        "result":customer['results']}), 201
    except:
        return jsonify({"code":"invalid request"
            }), 412

@api.route("/customers/<int:id>", methods=["DELETE"])
def delete_customer(id):
    try:
        customer = Customers.delete_customer(id=id)
        if not customer:
            return jsonify({
            "code": "could not delete record"
        }), 414
        return jsonify({
            "ok": "deleted"
        }), 201
    except:
        return jsonify({
            "code": "invalid request"
        }), 412

@api.route("/customers/<int:id>", methods=["GET"])
def get_customer(id):
    try:
        customer = Customers.get_customer(id=id)
        if not customer:
            return jsonify({
            "code": "could not fetch record"
        }), 414
        return jsonify({
            "ok": customer
        }), 201
    except:
        return jsonify({
            "code": "invalid request"
        }), 412


@api.route("/customers", methods=["GET"])
def get_customers():
    try:
        customers = Customers.get_customers()
        if not customers:
            return jsonify({
            "code": "customers table empty"
        }), 414
        return jsonify({
            "ok": customers
        }), 201
    except:
        return jsonify({
            "code": "invalid request"
        }), 412


@api.route("/customers/<int:customer_id>/orders", methods=["GET"])
def get_orders_by_customer(customer_id):
    try:
        data = Orders.get_orders_by_customer_id(customer_id)
        
        if not data:
            return jsonify({
                "ok": {
                    "orders": []
                }
            }), 200

        return jsonify({
            "ok": data
        }), 200

    except Exception as e:
        return jsonify({
            "code": "failed to retrieve orders for customer",
            "error": str(e)
        }), 500
""" ORDER ROUTES """

@api.route("/orders", methods=["POST"])
def create_order():
    data = request.get_json()
    try:
        order = Orders(
            cust_id=data["customer_id"],
            notes=data.get("notes"),
            dt=data.get("dt"),
            paid=data.get("paid"),
            visa_cash=data.get("visa_cash"),
            after_sale=data.get("after_sale")
        )
        order.store()
        return jsonify({
            "ok": "created",
            "order_id": order.id
        }), 201
    except:
        db.session.rollback()
        return jsonify({"code": "invalid request"}), 412


@api.route("/orders/<int:id>", methods=["PATCH"])
def update_order(id):
    data = request.get_json()
    
    try:
        notes = data.get("notes")
        dt = data.get("dt")
        paid = data.get("paid")
        visa_cash = data.get("visa_cash")
        cust_id = data.get("cust_id")
        after_sale = data.get("after_sale")

        order = Orders.patch_order(
            id=id,
            notes=notes,
            dt=dt,
            paid=paid,
            visa_cash=visa_cash,
            cust_id=cust_id,
            after_sale=after_sale
        )

        if not order:
            return jsonify({"code": "could not update record"}), 414
        
        return jsonify({
            "ok": "updated",
            "result": order['results']
        }), 201
    except:
        return jsonify({"code": "invalid request"}), 412


@api.route("/orders/<int:id>", methods=["DELETE"])
def delete_order(id):
    try:
        order = Orders.delete_order(id=id)
        if not order:
            return jsonify({"code": "could not delete record"}), 414
        return jsonify({"ok": "deleted"}), 201
    except:
        return jsonify({"code": "invalid request"}), 412


@api.route("/orders/<int:id>", methods=["GET"])
def get_order(id):
    try:
        order = Orders.get_order(id=id)
        if not order:
            return jsonify({"code": "could not fetch record"}), 414
        return jsonify({"ok": order}), 201
    except:
        return jsonify({"code": "invalid request"}), 412


@api.route("/orders", methods=["GET"])
def get_orders():
    if 1==1:#try:
        orders = Orders.get_orders()
        if not orders:
            return jsonify({"code": "orders table empty"}), 414
        return jsonify({"ok": orders}), 201
    #except:
        #return jsonify({"code": "invalid request"}), 412


@api.route("/orders/<int:order_id>/order-rows", methods=["GET"])
def get_order_rows_by_order(order_id):
    try:
        rows = OrderRows.get_rows_by_order_id(order_id=order_id)
        if not rows:
            return jsonify({
                "code": "no order rows found for this order"
            }), 414
            
        return jsonify({
            "ok": rows
        }), 201
    except:
        return jsonify({
            "code": "invalid request"
        }), 412

"""ORDER ROWS ROUTES"""


@api.route("/order-rows", methods=["POST"])
def create_order_row():
    data = request.get_json()
    try:
        row = OrderRows(
            order_id=data["order_id"],
            quantity=data.get("quantity"),
            descr=data.get("descr"),
            is_ordered=data.get("is_ordered"),
            value=data.get("value")
        )
        row.store()
        return jsonify({"ok": "created"}), 201
    except:
        return jsonify({"code": "invalid request"}), 412


@api.route("/order-rows/<int:id>", methods=["PATCH"])
def update_order_row(id):
    data = request.get_json()
    try:
        order_id = data.get("order_id")
        quantity = data.get("quantity")
        descr = data.get("descr")
        is_ordered = data.get("is_ordered")
        value = data.get("value")

        row = OrderRows.patch_order_row(
            id=id,
            order_id=order_id,
            quantity=quantity,
            descr=descr,
            is_ordered=is_ordered,
            value=value
        )

        if not row:
            return jsonify({"code": "could not update record"}), 414

        return jsonify({
            "ok": "updated",
            "result": row['results']
        }), 201
    except:
        return jsonify({"code": "invalid request"}), 412


@api.route("/order-rows/<int:id>", methods=["DELETE"])
def delete_order_row(id):
    try:
        row = OrderRows.delete_order_row(id=id)
        if not row:
            return jsonify({"code": "could not delete record"}), 414
        return jsonify({"ok": "deleted"}), 201
    except:
        return jsonify({"code": "invalid request"}), 412


@api.route("/order-rows/<int:id>", methods=["GET"])
def get_order_row(id):
    try:
        row = OrderRows.get_order_row(id=id)
        if not row:
            return jsonify({"code": "could not fetch record"}), 414
        return jsonify({"ok": row}), 201
    except:
        return jsonify({"code": "invalid request"}), 412


@api.route("/order-rows", methods=["GET"])
def get_order_rows():
    try:
        # Optional URL query parameter to filter rows by order ID (e.g. /order-rows?order_id=5)
        order_id = request.args.get("order_id", type=int)
        
        rows = OrderRows.get_order_rows(order_id=order_id)
        if not rows:
            return jsonify({"code": "order rows empty"}), 414
        return jsonify({"ok": rows}), 201
    except:
        return jsonify({"code": "invalid request"}), 412


#TEMPLATE RENDERING

from flask import render_template

# Web UI Route for rendering the Customers Dashboard
@api.route("/customers-page", methods=["GET"])
def customers_page():
    return render_template("customers_v2.html")

@api.route("/orders-page", methods=["GET"])
def orders_page():
    return render_template("orders_v3.html")

@api.route("/edit-order/<int:id>", methods=["GET"])
def edit_order(id):
    return render_template(
        "edit_order_v2.html",
        order_id=id
    )

@api.route("/add-order", methods=["GET"])
def add_order():
    return render_template(
        "add_order_v2.html"
    )
@api.route("/print-order/<int:id>", methods=["GET"])
def print_order(id):
    return render_template("print_v2.html")