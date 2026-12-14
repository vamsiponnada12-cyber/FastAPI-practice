create database if not exists shopease character set utf8mb4;
use shopease;
create table if not exists users (
id int auto_increment primary key,
name varchar(50) not null,
email varchar(254) not null unique,
password_hash varchar(255) not null,
is_verified boolean not null default false,
created_at timestamp not null default current_timestamp
);
