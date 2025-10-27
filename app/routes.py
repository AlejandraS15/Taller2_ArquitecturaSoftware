from flask import Blueprint, jsonify, render_template_string, current_app
import random, os
from .pokeneas_data import POKENEAS

bp = Blueprint('main', __name__)

def get_container_id():
    return os.getenv('HOSTNAME') or __import__('socket').gethostname()

@bp.route('/api/pokenea')
def api_pokenea():
    p = random.choice(POKENEAS)
    result = {
        "id": p["id"],
        "nombre": p["nombre"],
        "altura": p["altura"],
        "habilidad": p["habilidad"],
        "container_id": get_container_id()
    }
    return jsonify(result)

@bp.route('/pokenea')
def web_pokenea():
    p = random.choice(POKENEAS)
    # construye URL pública de S3: https://{bucket}.s3.{region}.amazonaws.com/{key}
    bucket = current_app.config.get('S3_BUCKET')
    region = os.getenv('AWS_REGION')
    image_url = f"https://{bucket}.s3.{region}.amazonaws.com/{p['imagen_key']}"
    html = """
    <html><body>
      <img src="{{img}}" alt="pokenea" style="max-width:300px;"/>
      <p>{{frase}}</p>
      <small>container_id: {{cid}}</small>
    </body></html>
    """
    return render_template_string(html, img=image_url, frase=p['frase'], cid=get_container_id())
