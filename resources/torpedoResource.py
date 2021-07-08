import json

from flask import Blueprint, request
from controller import usersController
from controller import torpedoController

torpedoResource = Blueprint("torpedoResource",__name__,template_folder="resources")

@torpedoResource.route('/v2/torpedos', methods=['POST'])
def save():
    retorno = ''
    obj = request.get_json()
    token = request.headers.get('Authorization')
    user = usersController.decode(token)
    if(user == 0):
        retorno = {
            "ret": "unsuccess",
            "motivo": 'token inválido',
        }
    else:
        retorno = torpedoController.save(obj, user)
    return json.dumps(retorno)

@torpedoResource.route('/v2/getsmss', methods=['GET'])
def getall():
    retorno = ''
    obj = request.get_json()
    token = request.headers.get('Authorization')
    user = usersController.decode(token)
    if (user == 0):
        retorno = {
            "ret": "unsuccess",
            "motivo": 'token inválido',
        }
    else:
        retorno = torpedoController.getSms(user.id)
    return json.dumps(retorno)

@torpedoResource.route('/v2/delete', methods=['POST'])
def delete():
    retorno = ''
    obj = request.get_json()
    token = request.headers.get('Authorization')
    user = usersController.decode(token)
    if (user == 0):
        retorno = {
            "ret": "unsuccess",
            "motivo": 'token inválido',
        }
    else:
        retorno = torpedoController.delete(obj)
    return json.dumps(retorno)

@torpedoResource.route('/v2/checkshipping', methods=['GET'])
def checkshipping():
    retorno = ''
    obj = request.get_json()
    token = request.headers.get('Authorization')
    user = usersController.decode(token)
    if (user == 0):
        retorno = {
            "ret": "unsuccess",
            "motivo": 'token inválido',
        }
    else:
        retorno = torpedoController.checkShipping(user.id)
    return json.dumps(retorno)