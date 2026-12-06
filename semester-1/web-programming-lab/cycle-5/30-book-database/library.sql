
CREATE DATABASE library;

USE library;

CREATE TABLE book (
    accession INT PRIMARY KEY,
    title VARCHAR(100),
    authors VARCHAR(100),
    edition VARCHAR(30),
    publisher VARCHAR(100)
);
