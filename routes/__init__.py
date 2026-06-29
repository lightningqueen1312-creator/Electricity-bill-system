from .home import home_bp
from .auth import auth_bp
from .history import history_bp
from .dashboard import dashboard_bp
from .admin import admin_bp
from .pdf import pdf_bp


def register_blueprints(app):
    blueprints = [
        home_bp,
        auth_bp,
        history_bp,
        dashboard_bp,
        admin_bp,
        pdf_bp
    ]

    for bp in blueprints:
        app.register_blueprint(bp)