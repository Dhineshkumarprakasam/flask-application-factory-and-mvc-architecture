from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()
migrate = Migrate()

def create_app():
    app = Flask(__name__)

    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///data.db'

    db.init_app(app)
    migrate.init_app(app,db)

    from app.routes.products import product_bp
    from app.routes.orders import order_bp
    from app.routes.main import main

    app.register_blueprint(product_bp)
    app.register_blueprint(order_bp)
    app.register_blueprint(main)

    return app