CREATE DATABASE college;

USE college;

CREATE TABLE student (
    id INT PRIMARY KEY,
    name VARCHAR(50),
    department VARCHAR(30),
    age INT
);

INSERT INTO student VALUES
(1, 'Arun', 'MCA', 22),
(2, 'Anu', 'BCA', 21),
(3, 'Rahul', 'MCA', 23),
(4, 'Meera', 'BSc CS', 20);