import os
from flask import Flask, jsonify
from dotenv import load_dotenv

# load_dotenv()

def create_app():
    app = Flask(__name__)

    app.config['DYNAMODB_TABLE'] = os.getenv('DYNAMODB_TABLE', 'AsyncTable')
    app.config['SQS_QUEUE_URL'] = os.getenv('SQS_QUEUE_URL', '')
    app.config['AWS_REGION'] = os.getenv('AWS_REGION', 'us-east-1')

    # --- LocalStack/Mock Service Config (CRITICAL CHANGES) ---
    # These will be set by compose.yml when running locally
    app.config['DYNAMODB_ENDPOINT_URL'] = os.getenv('DYNAMODB_ENDPOINT_URL')
    app.config['SQS_ENDPOINT_URL'] = os.getenv('SQS_ENDPOINT_URL')
    app.config['S3_ENDPOINT_URL'] = os.getenv('S3_ENDPOINT_URL')

    # Credentials for local testing (set by compose.yml)
    app.config['AWS_ACCESS_KEY_ID'] = os.getenv('AWS_ACCESS_KEY_ID')
    app.config['AWS_SECRET_ACCESS_KEY'] = os.getenv('AWS_SECRET_ACCESS_KEY')

    from .routes.jobs import jobs_bp
    from .routes.health import health_bp

    app.register_blueprint(jobs_bp)
    app.register_blueprint(health_bp)

    @app.route('/')
    def index():
        return jsonify({"service": "job-api", "status": "running"}), 200

    return app
