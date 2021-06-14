class User():
    def __init__(self,obj):
        if obj != '':
            self.add = obj.get("add")
            self.edit = obj.get("edit")
            self.dele = obj.get("del")
            self.id = 0
            self.nome = obj.get("nome")
            self.login = obj.get("login")
            self.senha = obj.get("senha")
            self.token = obj.get("token")
        else:
            self.add = True
            self.edit = False
            self.dele = False
            self.id = 0
            self.nome = ''
            self.login = ''
            self.senha = ''
            self.token = ''