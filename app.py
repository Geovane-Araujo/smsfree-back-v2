from flask import Flask
from resources.usersResource import userResource
from resources.torpedoResource import torpedoResource
from flask_cors import CORS
app = Flask(__name__)
CORS(app)



@app.route('/')
def hello_world():
    return 'Não Autorizado'

app.register_blueprint(userResource)
app.register_blueprint(torpedoResource)

if __name__ == '__main__':
    app.run()
