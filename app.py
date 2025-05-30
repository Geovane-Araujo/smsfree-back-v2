from flask import Flask, Blueprint
from resources.usersResource import userResource
from resources.torpedoResource import torpedoResource
from flask_cors import CORS

api = Blueprint('smartenvia', __name__)
app = Flask(__name__)
app.register_blueprint(api, url_prefix='/smartenvia')
CORS(app)



@app.route('/')
def hello_world():
    return 'Não Autorizado'

app.register_blueprint(userResource)
app.register_blueprint(torpedoResource)

if __name__ == '__main__':
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True
    )
