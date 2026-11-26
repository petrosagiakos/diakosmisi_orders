from app import db
from datetime import datetime
from sqlalchemy import or_, and_, func, case

class Customers(db.Model):
    __tablename__ = "customers"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255))
    afm = db.Column(db.String(15))
    phone1 = db.Column(db.String(15))
    phone2 = db.Column(db.String(15))
    email = db.Column(db.String(255))
    address = db.Column(db.String(255))

  
    def __init__(self,name,afm,phone1, phone2, email,address):
        self.name = name
        self.afm = afm
        self.phone1=phone1
        self.phone2 = phone2
        self.email = email
        self.address = address
    def store(self):
        db.session.add(self)
        db.session.commit()
        return self.id
    
    
    @classmethod
    def patch_customer(cls,*,id,name,afm,phone1,phone2,email,address):
        # Only owner can update
        customer = cls.query.filter(
            and_(
                cls.id == id,
               
            )
        ).one_or_none()

        if customer is None:
            return None

        # Update scalar fields
        if name is not None:
            customer.name = name
        if afm is not None:
            customer.afm = afm

        if phone1 is not None:
            customer.phone1 = phone1
        if phone2 is not None:
            customer.phone2 = phone2
        if email is not None:
            customer.email = email
        if address is not None:
            customer.address = address
        customer.updated_at = datetime.utcnow()
        
        

        db.session.commit()

        # Return updated customer in same format as fetch_customer
        result = {
            "results": [
                {
                    "id": customer.id,
                    "name": customer.name,
                    "afm": customer.afm,
                    "phone1": customer.phone1,
                    "phone2": customer.phone2,
                    "email": customer.email,
                    "address": customer.address,
                    "updatedAt": customer.updated_at
                }
            ]
        }

        return result
    @classmethod
    def delete_customer(cls,*,id):

        customer = cls.query.filter(
                cls.id == id,
               
            ).one_or_none()

        if customer is None:
            return False  # nor oute exists
            
        db.session.delete(customer)
        db.session.commit()
        return True

    @classmethod
    def get_customer(cls,*,id):

        customer = cls.query.filter(
                cls.id == id,
               
            ).one_or_none()

        if customer is None:
            return False  # nor oute exists
        result={
                "id":customer.id,
                "name":customer.name,
                "afm":customer.afm,
                "phone1":customer.phone1,
                "phone2":customer.phone2,
                "email":customer.email,
                "address":customer.address
            }
        
        
        return result
    @classmethod
    def get_customers(cls):

        customers = cls.query.filter().all()

        if customers is None:
            return False  # db empty exists

        result = {
            "customers":[]
        }



        for customer in customers:

            cust_json={"id":customer.id,
                "name":customer.name,
                "afm":customer.afm,
                "phone1":customer.phone1,
                "phone2":customer.phone2,
                "email":customer.email,
                "address":customer.address
                }
            result["customers"].append(cust_json)
        
        return result
"""    def get(self):
    def update(self):
    def delete(self):
class Orders(db.Model):
class OrderRows(db.Model):
class Users(db.Model):"""


class Orders(db.Model):
    __tablename__ = "orders"

    id = db.Column(db.Integer, primary_key=True)
    notes = db.Column(db.String(1000))
    dt = db.Column(db.Date, default=datetime.utcnow)
    paid = db.Column(db.Float)
    visa_cash = db.Column(db.Integer)
    cust_id = db.Column(db.Integer, db.ForeignKey('Customers.id', ondelete='CASCADE'), nullable=False)
    after_sale = db.Column(db.Float)

    # Optional: Set up a relationship back to the customer
    customer = db.relationship('Customers', backref=db.backref('orders', lazy=True, cascade='all, delete-orphan'))
    cust_id = db.Column(db.Integer, db.ForeignKey('customers.id', ondelete='CASCADE'), nullable=False)

    def __init__(self, cust_id, notes=None, dt=None, paid=None, visa_cash=None, after_sale=None):
        self.cust_id = cust_id
        self.notes = notes
        self.dt = dt if dt else datetime.utcnow()
        self.paid = paid
        self.visa_cash = visa_cash
        self.after_sale = after_sale

    def store(self):
        db.session.add(self)
        db.session.commit()
        return self.id

    @classmethod
    def patch_order(cls, *, id, notes=None, dt=None, paid=None, visa_cash=None, cust_id=None, after_sale=None):
        order = cls.query.filter(cls.id == id).one_or_none()

        if order is None:
            return None

        # Update scalar fields if provided
        if notes is not None:
            order.notes = notes
        if dt is not None:
            order.dt = dt
        if paid is not None:
            order.paid = paid
        if visa_cash is not None:
            order.visa_cash = visa_cash
        if cust_id is not None:
            order.cust_id = cust_id
        if after_sale is not None:
            order.after_sale = after_sale

        order.updated_at = datetime.utcnow()

        db.session.commit()

        # Return updated order in the target format
        result = {
            "results": [
                {
                    "id": order.id,
                    "notes": order.notes,
                    "dt": order.dt.isoformat() if order.dt else None,
                    "paid": order.paid,
                    "visa_cash": order.visa_cash,
                    "cust_id": order.cust_id,
                    "after_sale": order.after_sale,
                    "updatedAt": getattr(order, 'updated_at', None)
                }
            ]
        }

        return result

    @classmethod
    def delete_order(cls, *, id):
        order = cls.query.filter(cls.id == id).one_or_none()

        if order is None:
            return False

        try:
            OrderRows.query.filter(OrderRows.order_id == id).delete(synchronize_session=False)
            db.session.delete(order)
            db.session.commit()
            return True
        except Exception:
            db.session.rollback()
            raise
    @classmethod
    def get_order(cls, *, id):
        order = cls.query.filter(
            cls.id == id
        ).one_or_none()

        if order is None:
            return False

        result = {
            "id": order.id,
            "notes": order.notes,
            "dt": order.dt.isoformat() if order.dt else None,
            "paid": order.paid,
            "visa_cash": order.visa_cash,
            "cust_id": order.cust_id,
            "after_sale": order.after_sale
        }

        return result

    @classmethod
    def get_orders(cls):
        orders = (
        db.session.query(
            Orders.id,
            Orders.dt,
            Orders.paid,
            Orders.after_sale,
            Customers.name.label("customer_name"),

            func.coalesce(
                func.sum(OrderRows.quantity * OrderRows.value),
                0
            ).label("total"),

            func.count(OrderRows.id).label("rows"),

            func.sum(
                case(
                    (OrderRows.is_ordered == 1, 1),
                    else_=0
                )
            ).label("ordered_rows")
        )
        .join(Customers, Customers.id == Orders.cust_id)
        .outerjoin(OrderRows, OrderRows.order_id == Orders.id)
        .group_by(
            Orders.id,
            Orders.dt,
            Orders.paid,
            Orders.after_sale,
            Customers.name
        )
        .order_by(Orders.id.desc())
        .all()
        )

        result = {"orders": []}

        for order in orders:

            total = float(order.total or 0)

            discounted_total = (
                float(order.after_sale)
                if order.after_sale not in (None, 0)
                else total
            )

            paid = float(order.paid or 0)

            balance = discounted_total - paid

            is_ordered = (
                order.rows > 0 and
                order.rows == order.ordered_rows
            )

            result["orders"].append({

                "id": order.id,

                "dt": order.dt.isoformat() if order.dt else None,

                "customer_name": order.customer_name,

                "total": total,

                "after_sale": order.after_sale,

                "discounted_total": discounted_total,

                "paid": paid,

                "balance": balance,

                "is_ordered": is_ordered

            })

        return result 
    """
        orders = cls.query.filter().all()

        if not orders:
            return False

        result = {
            "orders": []
        }

        for order in orders:
            order_json = {
                "id": order.id,
                "notes": order.notes,
                "dt": order.dt.isoformat() if order.dt else None,
                "paid": order.paid,
                "visa_cash": order.visa_cash,
                "cust_id": order.cust_id,
                "after_sale": order.after_sale
            }
            result["orders"].append(order_json)

        return result"""
    @classmethod
    def get_orders_by_customer_id(cls, customer_id):
        """Fetch all orders associated with a specific customer_id."""
        orders = cls.query.filter(cls.cust_id == customer_id).all()

        if not orders:
            return None

        result = {"orders": []}

        for order in orders:
            result["orders"].append({
                "id": order.id,
                "customer_id": order.cust_id,
                "date": str(order.dt) if order.dt else None,
                "notes": order.notes,
                "total_after_discount": float(order.after_sale) if order.after_sale else 0.0,
                "paid_amount": float(order.paid) if order.paid else 0.0
            })

        return result


class OrderRows(db.Model):
    __tablename__ = "orderrows"

    id = db.Column(db.Integer, primary_key=True)
    quantity = db.Column(db.Float)
    descr = db.Column(db.String(1000))
    is_ordered = db.Column(db.Integer)
    value = db.Column(db.Float)
    
    # Foreign key referencing orders table
    order_id = db.Column(db.Integer, db.ForeignKey('orders.id', ondelete='CASCADE'), nullable=False)

    # Optional: Relationship back to Orders model
    order = db.relationship('Orders', backref=db.backref('order_rows', lazy=True, cascade='all, delete-orphan'))

    def __init__(self, order_id, quantity=None, descr=None, is_ordered=None, value=None):
        self.order_id = order_id
        self.quantity = quantity
        self.descr = descr
        self.is_ordered = is_ordered
        self.value = value

    def store(self):
        db.session.add(self)
        db.session.commit()
        return self.id

    @classmethod
    def patch_order_row(cls, *, id, order_id=None, quantity=None, descr=None, is_ordered=None, value=None):
        row = cls.query.filter(cls.id == id).one_or_none()

        if row is None:
            return None

        if order_id is not None:
            row.order_id = order_id
        if quantity is not None:
            row.quantity = quantity
        if descr is not None:
            row.descr = descr
        if is_ordered is not None:
            row.is_ordered = is_ordered
        if value is not None:
            row.value = value

        db.session.commit()

        return {
            "results": [
                {
                    "id": row.id,
                    "order_id": row.order_id,
                    "quantity": row.quantity,
                    "descr": row.descr,
                    "is_ordered": row.is_ordered,
                    "value": row.value
                }
            ]
        }

    @classmethod
    def delete_order_row(cls, *, id):
        row = cls.query.filter(cls.id == id).one_or_none()

        if row is None:
            return False

        db.session.delete(row)
        db.session.commit()
        return True

    @classmethod
    def get_order_row(cls, *, id):
        row = cls.query.filter(cls.id == id).one_or_none()

        if row is None:
            return False

        return {
            "id": row.id,
            "order_id": row.order_id,
            "quantity": row.quantity,
            "descr": row.descr,
            "is_ordered": row.is_ordered,
            "value": row.value
        }

    @classmethod
    def get_order_rows(cls, *, order_id=None):
        # Allow fetching all rows, or filtering by a specific order_id
        query = cls.query
        if order_id is not None:
            query = query.filter(cls.order_id == order_id)
            
        rows = query.all()

        if not rows:
            return False

        result = {"order_rows": []}

        for row in rows:
            result["order_rows"].append({
                "id": row.id,
                "order_id": row.order_id,
                "quantity": row.quantity,
                "descr": row.descr,
                "is_ordered": row.is_ordered,
                "value": row.value
            })

        return result


    @classmethod
    def get_rows_by_order_id(cls, *, order_id):
        """Fetch all order rows associated with a given order_id."""
        rows = cls.query.filter(cls.order_id == order_id).all()

        if not rows:
            return False

        result = {"order_rows": []}

        for row in rows:
            result["order_rows"].append({
                "id": row.id,
                "order_id": row.order_id,
                "quantity": row.quantity,
                "descr": row.descr,
                "is_ordered": row.is_ordered,
                "value": row.value
            })

        return result