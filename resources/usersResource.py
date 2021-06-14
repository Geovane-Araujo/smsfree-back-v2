import json

from flask import Blueprint, request
from controller import usersController
from model.user import User

userResource = Blueprint('userResource',__name__, template_folder='resources')

@userResource.route('/api/v2/users',methods=['POST'])
def save():
    obj = request.get_json()
    us = User(obj)
    ret = usersController.save(us)
    return json.dumps(ret)

@userResource.route('/api/v2/users/<int:id>',methods=['GET'])
def getById(id):
    obj = usersController.getById(id)
    return json.dumps(obj)

@userResource.route('/api/v2/login',methods=['POST'])
def login():
    obj = request.get_json()
    ret = usersController.authLogin(obj)
    return json.dumps(ret)