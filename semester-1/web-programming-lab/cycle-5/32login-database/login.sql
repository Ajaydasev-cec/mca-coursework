CREATE DATABASE login_db;

USE login_db;

CREATE TABLE users (
    username VARCHAR(50),
    password VARCHAR(50)
);

INSERT INTO users VALUES ('admin', '1234');