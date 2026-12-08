-- Student Performance Analysis System
-- Class XII CBSE Informatics Practices (2026-27)
-- MySQL 8.0 Database Setup & Verification Queries

CREATE DATABASE IF NOT EXISTS school_analytics;
USE school_analytics;

DROP TABLE IF EXISTS students;

CREATE TABLE students (
    StudentID VARCHAR(10) PRIMARY KEY,
    Name VARCHAR(50) NOT NULL,
    English INT CHECK (English BETWEEN 0 AND 100),
    Physics INT CHECK (Physics BETWEEN 0 AND 100),
    Chemistry INT CHECK (Chemistry BETWEEN 0 AND 100),
    Mathematics INT CHECK (Mathematics BETWEEN 0 AND 100),
    ComputerScience INT CHECK (ComputerScience BETWEEN 0 AND 100)
);

INSERT INTO students (
    StudentID, Name, English, Physics, Chemistry, Mathematics, ComputerScience
) VALUES
    ('S001', 'Aarav',   78, 82, 80, 88, 91),
    ('S002', 'Diya',    88, 91, 89, 94, 95),
    ('S003', 'Kabir',   69, 72, 70, 76, 81),
    ('S004', 'Meera',   92, 87, 90, 94, 96),
    ('S005', 'Ishaan',  58, 61, 55, 68, 59),
    ('S006', 'Sana',    95, 96, 94, 93, 98),
    ('S007', 'Reyansh', 74, 78, 75, 79, 85),
    ('S008', 'Anaya',   83, 80, 86, 84, 90),
    ('S009', 'Vihaan',  67, 70, 60, 73, 82),
    ('S010', 'Myra',    84, 81, 85, 80, 82);

-- Verification Query: Display all student records ordered by StudentID
SELECT * FROM students ORDER BY StudentID;

-- Merit Query: Top 3 performers by percentage
SELECT
    StudentID,
    Name,
    (English + Physics + Chemistry + Mathematics + ComputerScience) AS Total,
    ROUND((English + Physics + Chemistry + Mathematics + ComputerScience) / 5.0, 2) AS Percentage
FROM students
ORDER BY Percentage DESC
LIMIT 3;
