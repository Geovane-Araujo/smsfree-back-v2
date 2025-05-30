create database smart_envia;

create table if not exists users(



    id int(11) AUTO_INCREMENT,
    nome varchar(70),
    login varchar(80),
    senha varchar(20),
    token varchar(400),
    ativo smallint,
    type smallint, -- 0 adm full e 1 usuario commum
    constraint id_users primary key (id)
);

create table if not exists torpedos(

    id int(11) AUTO_INCREMENT,
    mensagem varchar(500),
    idusuario int,
    status smallint,
    dataagendamento timestamp,
    dataenvio timestamp,
    constraint id_torpedos primary key (id)
);

create table if not exists destinatarios(
    id int(11) AUTO_INCREMENT,
    idmensagem int,
    fone varchar(11),
    constraint id_destinatarios primary key (id)
);

alter table destinatarios add constraint fk_torpedos foreign key (idmensagem) references torpedos(id) on delete cascade;
alter table torpedos add constraint fk_users foreign key (idusuario) references users(id);


create or replace view vw_smsenviados as
select torpedos.id, SUBSTRING(torpedos.mensagem,1,50)as Mensagem ,
DATE_FORMAT(dataagendamento,"%d/%m/%Y") as dataagendamento,
count(destinatarios.id)as quantidadeenviados,
case status when 1 then 'Enviado' else 'Não enviado' end status,
torpedos.idusuario
from destinatarios
	inner join torpedos on torpedos.id = destinatarios.idmensagem
group by torpedos.id,torpedos.mensagem,dataagendamento,status,torpedos.idusuario
limit 50;


