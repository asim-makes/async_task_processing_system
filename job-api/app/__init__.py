import os
from flask import Flask, jsonify
from dotenv import load_dotenv

load_dotenv()

def create_app():
    app = Flask(__name__)

    app.config['DYNAMODB_TABLE'] = os.getenv('DYNAMODB_TABLE', 'AsyncTable')
    app.config['SQS_QUEUE_URL'] = os.getenv('SQS_QUEUE_URL', '')
    app.config['AWS_REGION'] = os.getenv('AWS_REGION', 'us-east-1')

    from .routes.jobs import jobs_bp
    from .routes.health import health_bp

    app.register_blueprint(jobs_bp)
    app.register_blueprint(health_bp)

    @app.route('/')
    def index():
        return jsonify({"service": "job-api", "status": "running"}), 200

    return app
