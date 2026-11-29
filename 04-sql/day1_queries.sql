CREATE DATABASE IF NOT EXISTS practice;
USE practice;

CREATE TABLE students (
    id INT PRIMARY KEY,
    name VARCHAR(50),
    city VARCHAR(50),
    marks INT,
    age INT
);

INSERT INTO students VALUES
(1, 'Amit',  'Bhopal',  85, 20),
(2, 'Riya',  'Indore',  92, 19),
(3, 'Karan', 'Bhopal',  70, 21),
(4, 'Neha',  'Delhi',   88, 20),
(5, 'Rahul', 'Indore',  65, 22),
(6, 'Sneha', 'Delhi',   95, 19),
(7, 'Vikas', 'Bhopal',  78, 21),
(8, 'Pooja', 'Mumbai',  82, 20);