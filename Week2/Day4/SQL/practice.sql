CREATE TABLE IF NOT EXISTS Students (
        Student_ID INTEGER PRIMARY KEY,
        Name TEXT,
        Age INTEGER,
        Marks REAL
    );


INSERT INTO Students (Student_ID, Name, Age, Marks)
VALUES
(1, 'Ali Ahmed', 20, 85.5),
(2, 'Sara Khan', 21, 92.0),
(3, 'Usman Tariq', 19, 78.5),
(4, 'Ayesha Malik', 22, 88.0),
(5, 'Ahmed Raza', 20, 67.5),
(6, 'Fatima Noor', 21, 95.0),
(7, 'Hassan Ali', 23, 72.5),
(8, 'Zainab Iqbal', 19, 89.5),
(9, 'Bilal Hussain', 22, 81.0),
(10, 'Maryam Shah', 20, 76.5);
