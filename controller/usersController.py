import dbm
import json

import mysql

from model.user import User
from smsConnection import smsconnection
from model import user
from functions import security

def save(obj):

    retorno = ''

    try:
        connect = smsconnection.new_connection()
        if obj.add:
            sql = "insert into users(nome,login,senha,type,ativo,token) " \
                  "values(%s, %s, %s,%s,%s,%s)"
            obj.token = security.encode()
            values = (obj.nome, obj.login, obj.senha, 1, 1,obj.token)
            cursor = connect.cursor()
            cursor.execute(sql, values)
            connect.commit()

        cursor.close()
        retorno = {
            'ret': 'success',
            'motivo': 'OK',
            'obj': json.dumps(obj.__dict__)
        }
    except mysql.connector.Error as err:
        retorno = {
            "ret": "unsuccess",
            "motivo": err.msg,
            "obj": ""
        }
    finally:
        connect.close()
    return retorno

def getById(id):

    try:
        conect = smsconnection.new_connection()
        cursor = conect.cursor()
        sql = f"select * from users where id = {id}"
        cursor.execute(sql)
        rs = cursor.fetchone()

        user = User('')

        user.id = rs[0]
        user.nome = rs[1]
        user.login = rs[2]
        user.senha = rs[3]
        user.token = rs[4]

        cursor.close()
        retorno = {
            "ret": "unsuccess",
            "motivo": "OK",
            "obj": json.dumps(user.__dict__)
        }

    except mysql.connector.Error as err:
        retorno = {
            "ret": "unsuccess",
            "motivo": err.msg,
            "obj": ""
        }
    finally:
        conect.close()
    return retorno

def authLogin(obj):

    try:
        conect = smsconnection.new_connection()
        cursor = conect.cursor()
        sql = f"select * from users where login = '{obj.get('login')}' and senha = '{obj.get('senha')}'"


        cursor.execute(sql)
        rs = cursor.fetchone()

        user = User('')

        if rs == None:
            retorno = {
                "ret": "unsuccess",
                "motivo": "Usuário ou senha incorretos!!",
                "obj": ""
            }
        else:
            user.id = rs[0]
            user.nome = rs[1]
            user.login = rs[2]
            user.senha = rs[3]
            user.token = rs[4]
            obj = {
                "token": user.token,
                "nome": user.nome
            }
            retorno = {
                "ret": "success",
                "motivo": "OK",
                "obj": obj
            }

        cursor.close()

    except mysql.connector.Error as err:
        retorno = {
            "ret": "unsuccess",
            "motivo": err.msg,
            "obj": ""
        }
    finally:
        conect.close()
    return retorno

def decode(token):

    token = token.split()
    token = token[1]

    conect = smsconnection.new_connection()
    cursor = conect.cursor()
    sql = f"select * from users where token = '{token}'"

    cursor.execute(sql)
    rs = cursor.fetchone()

    user = User('')

    if rs == None:
        user = 0
    else:
        user.id = rs[0]
        user.nome = rs[1]
        user.login = rs[2]
        user.senha = rs[3]
        user.token = rs[4]
    cursor.close()
    conect.close()
    return user