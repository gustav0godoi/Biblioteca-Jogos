CREATE DATABASE IF NOT EXISTS godogames;

USE godogames;

CREATE TABLE IF NOT EXISTS tb_generos (
    id_genero INT NOT NULL AUTO_INCREMENT,
    genero VARCHAR(45) NOT NULL,
    CONSTRAINT PK_tb_generos PRIMARY KEY (id_genero)
);

CREATE TABLE IF NOT EXISTS tb_plataformas (
    id_plataforma INT NOT NULL AUTO_INCREMENT,
    plataforma VARCHAR(45) NOT NULL,
    CONSTRAINT PK_tb_plataformas PRIMARY KEY (id_plataforma)
);

CREATE TABLE IF NOT EXISTS tb_status (
    id_status INT NOT NULL AUTO_INCREMENT,
    descricao VARCHAR(20) NOT NULL,
    CONSTRAINT PK_tb_status PRIMARY KEY (id_status)
);

CREATE TABLE IF NOT EXISTS tb_usuarios (
    id_usuario INT NOT NULL AUTO_INCREMENT,
    login VARCHAR(45) NOT NULL UNIQUE,
    senha VARCHAR(255) NOT NULL, -- Tamanho maior pensando em hash de senha
    CONSTRAINT PK_tb_usuarios PRIMARY KEY (id_usuario)
);

CREATE TABLE IF NOT EXISTS tb_jogos (
    id_jogo INT NOT NULL AUTO_INCREMENT,
    titulo VARCHAR(75) NOT NULL,
    id_genero INT NOT NULL,
    id_plataforma INT NOT NULL,
    id_status INT NOT NULL,
    id_usuario INT NOT NULL,
    CONSTRAINT PK_tb_jogos PRIMARY KEY (id_jogo),
    CONSTRAINT FK_tb_jogos_genero FOREIGN KEY (id_genero) REFERENCES tb_generos (id_genero),
    CONSTRAINT FK_tb_jogos_plataforma FOREIGN KEY (id_plataforma) REFERENCES tb_plataformas (id_plataforma),
    CONSTRAINT FK_tb_jogos_status FOREIGN KEY (id_status) REFERENCES tb_status (id_status),
    CONSTRAINT FK_tb_jogos_usuario FOREIGN KEY (id_usuario) REFERENCES tb_usuarios (id_usuario)
);


INSERT INTO tb_status (descricao) VALUES ('Não Jogado'), ('Jogado'), ('Zerado');
INSERT INTO tb_plataformas (plataforma) VALUES ('PC'), ('PS5'), ('Switch');