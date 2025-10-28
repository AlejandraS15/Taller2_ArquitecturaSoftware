import os
from flask import Flask
import boto3

def create_app():
    app = Flask(__name__)
    app.config['S3_BUCKET'] = os.getenv('S3_BUCKET')
    app.s3_client = boto3.client(
        's3',
        aws_access_key_id=os.getenv('AWS_ACCESS_KEY_ID'),
        aws_secret_access_key=os.getenv('AWS_SECRET_ACCESS_KEY'),
        region_name=os.getenv('AWS_REGION', 'us-east-1').strip().split()[-1]

    )
    from .routes import bp
    app.register_blueprint(bp)
    return app
