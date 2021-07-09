import mysql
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

        allobjects = []
        for ab in rs:
            mensagens = {
                "id": "",
                "mensagem": "",
                "quantidade": "",
                "status": ""
            }
            mensagens["id"] = ab[0]
            mensagens["mensagem"] = ab[1]
            mensagens["dataagendamento"] = ab[2]
            mensagens["quantidade"] = ab[3]
            mensagens["status"] = ab[4]
            allobjects.append(mensagens)

        retorno = {
            "ret": "success",
            "motivo": "Ok",
            "obj": allobjects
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
        #sqltime = f"SET @@session.time_zone = \"-3:00\"";
        sql = f"select id, mensagem from torpedos where status = 0 and dataagendamento < DATE_ADD(now(), INTERVAL 60 HOUR_MINUTE) and idusuario = {id}"
        connect = smsconnection.new_connection()

        cursor = connect.cursor()
        #cursor.execute(sqltime)
        cursor.execute(sql)
        rs = cursor.fetchall()

        allobjects = []
        for ob in rs:
            mensagens = {
                "id": "",
                "mensagem": "",
                "destinatarios": ""
            }
            mensagens["id"] = ob[0]
            mensagens["mensagem"] = ob[1]
            mensagens["destinatarios"] = destinatarios(ob[0],connect)
            allobjects.append(mensagens)

        sql = f"update torpedos set status = 1 where status = 0 and dataagendamento < DATE_ADD(now(), INTERVAL 60 HOUR_MINUTE) and idusuario = {id}"
        cursor.execute(sql)
        connect.commit()

        retorno = {
            "ret": "success",
            "motivo": "OK",
            "obj": allobjects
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



    sql = f"select fone from destinatarios where idmensagem = {id}"
    cursor = connect.cursor()
    cursor.execute(sql)
    rs = cursor.fetchall()
    destinatarios = []
    for r in rs:
        fones = {
            "fone": ""
        }
        fones["fone"] = r[0]
        destinatarios.append(fones)

    cursor.close()
    return destinatarios

def delete(obj):

    retorno = ''
    try:
        connect = smsconnection.new_connection()

        ids = ''
        for ob in obj:
           ids += str(ob["id"]) + ','

        sql = f"delete from torpedos where id in({ids[:-1]})"

        cursor = connect.cursor()
        cursor.execute(sql)
        connect.commit()

        connect.close()
        retorno = {
            'ret': 'success',
            'motivo': 'OK',
            'obj': 'Smss Excluidos'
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