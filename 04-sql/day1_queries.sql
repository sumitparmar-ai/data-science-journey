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

-- Saare students ki poori table dikhao.--
select * from students; 
-- Saare students ki poori table dikhao.
-- Sirf name aur city dikhao.
-- Jinke marks 80 se zyada hain, unke naam dikhao.
-- Sirf Bhopal ke students dikhao.
-- Marks ke hisaab se students ko bade se chhote order mein dikhao.
-- Top 3 marks wale students dikhao (ORDER BY + LIMIT).
-- 20 saal ya usse zyada age wale students dikhao.
-- Jinke marks 70 aur 90 ke beech hain unhe dikhao (BETWEEN).
-- Wo students dikhao jo Delhi ya Indore se hain (IN).
-- Jinke naam A se shuru hote hain (LIKE 'A%').

-- Q1.Saare students ki poori table dikhao.
select*from students;

-- Q2.Sirf name aur city dikhao.
select name,city from student;

-- Q3.Jinke marks 80 se zyada hain, unke naam dikhao.
select name from students where marks>80;

-- Sirf Bhopal ke students dikhao.
select name from students where city = 'Bhopal'

-- Q.4 Marks ke hisaab se students ko bade se chhote order mein dikhao.
select*from students order by marks DESC;

-- Top 3 marks wale students dikhao (ORDER BY + LIMIT).
select*from students order by marks DESC limit 3;

-- Q6.20 saal ya usse zyada age wale students dikhao.
select * from students where age>=20;

-- Q7.Jinke marks 70 aur 90 ke beech hain unhe dikhao (BETWEEN).
select*from students where marks between 70 and 90;

-- Q8.Wo students dikhao jo Delhi ya Indore se hain (IN).
select*from students where city in ('Delhi','Indore')

-- Jinke naam A se shuru hote hain (LIKE 'A%').
select*from students where name like'A%';

