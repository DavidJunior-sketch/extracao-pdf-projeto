from flask import Flask
from app.config.database import SQLALCHEMY_DATABASE_URI, SQLALCHEMY_TRACK_MODIFICATIONS
from app.extensions import db, migrate
from app.routes.ExampleRoutes import example_routes
from app.routes.PDFRoutes import pdf_bp

def create_app():
    app = Flask(__name__)

    app.config["SQLALCHEMY_DATABASE_URI"] = SQLALCHEMY_DATABASE_URI
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = SQLALCHEMY_TRACK_MODIFICATIONS

    db.init_app(app)
    migrate.init_app(app, db)

    # Necessário importar as Models aqui.
    from app.models import Example
    from app.models.PDFModels import PDFModel


    # Registre as rotas aqui, igual no exemplo abaixo.
    app.register_blueprint(example_routes)
    app.register_blueprint(pdf_bp)

    return app
