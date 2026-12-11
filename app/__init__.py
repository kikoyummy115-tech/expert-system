from flask import Flask
from config import Config
from extensions import db, migrate 
    
def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)    

    db.init_app(app=app)
    migrate.init_app(app=app, db=db)
    
    with app.app_context():
        db.create_all()
    
    from app.routes.expert import expert_bp
    from app.routes.public import public_bp
    from app.routes.consultation import consultation_bp
    
    
    app.register_blueprint(expert_bp)
    app.register_blueprint(public_bp)
    app.register_blueprint(consultation_bp)
    
    return app