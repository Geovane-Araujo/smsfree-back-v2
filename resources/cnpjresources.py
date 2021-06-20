import json

import mysql
from flask import Blueprint, request
from smsConnection import smsconnection
from datetime import datetime

cnpjResource = Blueprint("cnpjResource",__name__,template_folder="resources")

@cnpjResource.route('/v2/cnpj', methods=['GET'])
def getall():
    mydb = smsconnection.new_connection("adonais1_cnpj")
    obj = request.get_json()
    empresas = open(obj.get("caminho"))
    log = open(obj.get("log"), "w")
    i = 1
    for empresa in empresas:
        dadosempresa = empresa.split('";')
        cnpj = dadosempresa[0].replace('"','') + dadosempresa[1].replace('"','') +dadosempresa[2].replace('"','')
        tipo = dadosempresa[3].replace('"','')
        fantasia = dadosempresa[4].replace('"','')
        situacao = dadosempresa[5].replace('"','')
        datasituacao = dadosempresa[6].replace('"','')
        motivosituacao = dadosempresa[7].replace('"','')
        nomecidadeexterior = dadosempresa[8].replace('"','')
        pais = dadosempresa[9].replace('"','')
        inicioatividade = dadosempresa[10].replace('"','')
        cnaeprincipal = dadosempresa[11].replace('"','')
        tipologradouro = dadosempresa[13].replace('"','')
        logradouro = dadosempresa[14].replace('"','')
        numero = dadosempresa[15].replace('"','')
        complemento = dadosempresa[16].replace('"','')
        bairro = dadosempresa[17].replace('"','')
        cep = dadosempresa[18].replace('"','')
        uf = dadosempresa[19].replace('"','')
        municipio = dadosempresa[20].replace('"','')
        telefoneprincipal = dadosempresa[21].replace('"','') + dadosempresa[22].replace('"','')
        telefonesecundario = dadosempresa[23].replace('"','') + dadosempresa[24].replace('"','')
        email = dadosempresa[27].replace('"','')
        situacaoespecial = dadosempresa[28].replace('"','')
        datasituacaoespecial = validaDados(dadosempresa[29].replace('"','').replace('\n',''))

        sql = "insert into empresas (cnpj,tipo,fantasia,	situacao,datasituacao,motivosituacao,nomecidadeexterior,pais,"\
        "inicioatividade,cnaeprincipal,tipologradouro,logradouro,numero,	complemento,bairro,"\
        "cep,uf,	telefoneprincipal,	telefonesecundario,	email,	situacaoespecial,datasituacaoespecial,municipio)"\
        "values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"

        values = (cnpj,tipo,fantasia,	situacao,datasituacao,motivosituacao,nomecidadeexterior,pais,
                inicioatividade,cnaeprincipal,tipologradouro,logradouro,numero,	complemento[0:49],bairro,
                cep[0:8],uf,	telefoneprincipal,	telefonesecundario,	email,	situacaoespecial,
                datasituacaoespecial,municipio)
        try:
            cursor = mydb.cursor()
            cursor.execute(sql, values)
            id = cursor.lastrowid
            mydb.commit()

            cnaesecundarias = dadosempresa[11].replace('"','')
            for cnaesec in cnaesecundarias.split(","):
                sqlsec = "insert into cnaessec(cnae,idempresa) values (%s,%s)"
                valuessec = (cnaesec, id)

                try:
                    cursorsec = mydb.cursor()
                    cursorsec.execute(sqlsec, valuessec)
                    mydb.commit()
                except mysql.connector.Error as err:
                    log.writelines(dadosempresa)

        except mysql.connector.Error as err:
            log.writelines(dadosempresa)

        print(str(i) + " Empresa: " + fantasia)
        i = i + 1
    mydb.close()
    log.close()
    return json.dumps('Deu Boa')

def validaDados(dado):
    if(dado == '\n' or dado == ''):
        dado = None
    return dado

@cnpjResource.route('/v2/cnpj/verifica',methods=['GET'])
def get():
    return "Em Operação!!!"

def initCnpj():
    mydb = smsconnection.new_connection("adonais1_cnpj")
    empresas = open("C:\\Users\\geova\\Downloads\\K3241.K03200Y0.D10510.ESTABELE\\K3241.K03200Y0.D10510.ESTABELE")
    log = open("C:\\Users\\geova\\Downloads\\K3241.K03200Y0.D10510.ESTABELE\\log.txt", "w")
    i = 1
    for empresa in empresas:
        dadosempresa = empresa.split('";')
        cnpj = dadosempresa[0].replace('"','') + dadosempresa[1].replace('"','') +dadosempresa[2].replace('"','')
        tipo = dadosempresa[3].replace('"','')
        fantasia = dadosempresa[4].replace('"','')
        situacao = dadosempresa[5].replace('"','')
        datasituacao = dadosempresa[6].replace('"','')
        motivosituacao = dadosempresa[7].replace('"','')
        nomecidadeexterior = dadosempresa[8].replace('"','')
        pais = dadosempresa[9].replace('"','')
        inicioatividade = dadosempresa[10].replace('"','')
        cnaeprincipal = dadosempresa[11].replace('"','')
        tipologradouro = dadosempresa[13].replace('"','')
        logradouro = dadosempresa[14].replace('"','')
        numero = dadosempresa[15].replace('"','')
        complemento = dadosempresa[16].replace('"','')
        bairro = dadosempresa[17].replace('"','')
        cep = dadosempresa[18].replace('"','')
        uf = dadosempresa[19].replace('"','')
        municipio = dadosempresa[20].replace('"','')
        telefoneprincipal = dadosempresa[21].replace('"','') + dadosempresa[22].replace('"','')
        telefonesecundario = dadosempresa[23].replace('"','') + dadosempresa[24].replace('"','')
        email = dadosempresa[27].replace('"','')
        situacaoespecial = dadosempresa[28].replace('"','')
        datasituacaoespecial = validaDados(dadosempresa[29].replace('"','').replace('\n',''))

        sql = "insert into empresas (cnpj,tipo,fantasia,	situacao,datasituacao,motivosituacao,nomecidadeexterior,pais,"\
        "inicioatividade,cnaeprincipal,tipologradouro,logradouro,numero,	complemento,bairro,"\
        "cep,uf,	telefoneprincipal,	telefonesecundario,	email,	situacaoespecial,datasituacaoespecial,municipio)"\
        "values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"

        values = (cnpj,tipo,fantasia,	situacao,datasituacao,motivosituacao,nomecidadeexterior,pais,
                inicioatividade,cnaeprincipal,tipologradouro,logradouro,numero,	complemento[0:49],bairro,
                cep[0:8],uf,	telefoneprincipal,	telefonesecundario,	email,	situacaoespecial,
                datasituacaoespecial,municipio)
        try:
            cursor = mydb.cursor()
            cursor.execute(sql, values)
            id = cursor.lastrowid
            mydb.commit()

            cnaesecundarias = dadosempresa[11].replace('"','')
            for cnaesec in cnaesecundarias.split(","):
                sqlsec = "insert into cnaessec(cnae,idempresa) values (%s,%s)"
                valuessec = (cnaesec, id)

                try:
                    cursorsec = mydb.cursor()
                    cursorsec.execute(sqlsec, valuessec)
                    mydb.commit()
                except mysql.connector.Error as err:
                    log.writelines(dadosempresa)

        except mysql.connector.Error as err:
            log.writelines(dadosempresa)

        print(str(i) + " Empresa: " + fantasia)
        i = i + 1
    mydb.close()
    log.close()
    print("Finalizou")