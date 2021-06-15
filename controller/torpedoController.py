import mysql
from flask import json

from functions import security
from smsConnection import smsconnection


def save(obj, user):

    retorno = ''

    try:
        connect = smsconnection.new_connection()

        mensagem = obj.get('mensagem')
        destinatarios = obj.get('destinatarios')
        dataagendamento = obj.get('dataagendamento')
        idusuario = user.id


        sql = "insert into torpedos(mensagem,dataagendamento,idusuario) " \
              "values(%s, %s, %s)"
        values = (mensagem, dataagendamento, idusuario)

        cursor = connect.cursor()
        cursor.execute(sql, values)
        id = cursor.lastrowid
        connect.commit()


        for destinatario in destinatarios:
            sql = "insert into destinatarios(idmensagem, fone)  values(%s, %s)"
            values = (id, destinatario.get("fone"))
            cursor = connect.cursor()
            cursor.execute(sql, values)

        connect.commit()
        cursor.close()
        retorno = {
            'ret': 'success',
            'motivo': 'OK',
            'obj': 'Smss incluidos na fila para envio'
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

def getSms(id):

    try:
        sql = f"select * from vw_smsenviados where idusuario = {id}"
        connect = smsconnection.new_connection()

        cursor = connect.cursor()
        cursor.execute(sql)
        rs = cursor.fetchall()
        mensagens = {
            "id": '',
            "fone": '',
            "dataagendamento": '',
            "status": ''
        }
        allobjects = []
        for ob in rs:
            dest = mensagens
            dest['id'] = rs[0],
            dest['fone'] = rs[1],
            dest['dataagendamento'] = rs[2]
            dest['status'] = rs[3]
            allobjects.append(dest)

        retorno = {
            "ret": "unsuccess",
            "motivo": json.dumps(allobjects),
            "obj": ""
        }


    except mysql.connector.Error as err:
        retorno = {
            "ret": "unsuccess",
            "motivo": err.msg,
            "obj": ""
        }
    finally:
        cursor.close()
        connect.close()
    return retorno

def checkShipping(id):

    try:
        sql = f"select id, mensagem from torpedos where status = 0 and dataagendamento < now() and idusuario = {id}"
        connect = smsconnection.new_connection()

        cursor = connect.cursor()
        cursor.execute(sql)
        rs = cursor.fetchall()
        mensagens = {
            "id": '',
            "mensagem": '',
        }

        allobjects = []
        for ob in rs:
            dest = mensagens
            dest['id'] = ob[0],
            dest['mensagem'] = ob[1],
            dest['destinatarios'] = destinatarios(ob[0],connect)
            allobjects.append(dest)

        sql = f"update torpedos set status = 1 where status = 0 and dataagendamento < now() and idusuario = {id}"
        cursor.execute(sql)
        connect.commit()

        retorno = {
            "ret": "success",
            "motivo": json.dumps(allobjects),
            "obj": ""
        }

    except mysql.connector.Error as err:
        retorno = {
            "ret": "unsuccess",
            "motivo": err.msg,
            "obj": ""
        }
    finally:
        cursor.close()
        connect.close()
    return retorno
def destinatarios(id, connect):

    dest = {
        "fone": ''
    }

    sql = f"select fone from destinatarios where idmensagem = {id}"
    cursor = connect.cursor()
    cursor.execute(sql)
    rs = cursor.fetchall()
    destinatarios = []
    for r in rs:
        dt = dest
        dt['fone'] = r[0]
        destinatarios.append(dt)

    cursor.close()
    return destinatarios

