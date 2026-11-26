from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from app.config import config
#from app.midleware import register_middleware
db = SQLAlchemy()


def create_app(config_name='development'):
    app=Flask(__name__, static_folder="static")
    app.config.from_object(config[config_name])
    
 

    db.init_app(app)



    from app.src import api as src_api
    app.register_blueprint(src_api)

    #from app.errors import register_error_handlers
    #register_error_handlers(app)

    from app.midleware import register_middleware
    register_middleware(app)

    return app
