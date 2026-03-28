from flask import Flask

from .config import DevelopmentConfig
from .extensions import db
from .models import Brand, Category, Customer, Product, Sale, Store, StoreType
from .upload_db import (
    brand_upload,
    category_upload,
    customer_upload,
    product_upload,
    sale_upload,
    store_type_upload,
    store_upload,
)
from app.views import main


def create_app():
    app = Flask(__name__)
    app.config.from_object(DevelopmentConfig)

    db.init_app(app)

    with app.app_context():
        db.create_all()
        brand_upload()
        category_upload()
        store_type_upload()
        product_upload()
        store_upload()
        customer_upload()
        sale_upload()

    app.register_blueprint(main)

    return app
