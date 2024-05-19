-- 插入 roles 表中的数据
INSERT INTO roles (roleName) VALUES ('teacher'), ('student'), ('admin');

-- 插入样例数据到 department 表
INSERT INTO department (deptID, deptName, stuName) VALUES
    (501, 'Science Department', 'John Smith'),
    (502, 'Engineering Department', 'Emily Johnson'),
    (503, 'Biology Department', 'Michael Brown'),
    (504, 'Business Department', 'Jessica Davis'),
    (505, 'Psychology Department', 'David Wilson'),
    (506, 'Physics Department', 'Robert Taylor');

-- 插入样例数据到 major 表
INSERT INTO major (majorID, majorName, deptID) VALUES
    (401, 'Computer Science', 501),
    (402, 'Engineering', 502),
    (403, 'Biology', 503),
    (404, 'Business', 504),
    (405, 'Psychology', 505),
    (406, 'Physics', 506);

-- 插入样例数据到 class 表
INSERT INTO class (classID, className, majorID) VALUES
    (301, 'Class A', 401),
    (302, 'Class B', 402),
    (303, 'Class C', 403),
    (304, 'Class D', 404),
    (305, 'Class E', 405),
    (306, 'Class F', 406);

-- 插入样例数据到 users 表
-- 插入老师数据
INSERT INTO users (id, username, password, roleID) VALUES
    (1, '101', 'password1', 1),  -- teacher John Doe
    (2, '102', 'password5', 1),  -- teacher Jane Smith
    (3, '103', 'password8', 1),  -- teacher Alice Johnson
    (4, '104', 'password11', 1),  -- teacher Bob Brown
    (5, '105', 'password14', 1);  -- teacher Emily Williams

-- 插入学生数据
INSERT INTO users (id, username, password, roleID) VALUES
    (6, '201', 'password2', 2),  -- student Michael Johnson
    (7, '202', 'password3', 2),  -- student Jessica Miller
    (8, '203', 'password4', 2),  -- student David Wilson
    (9, '204', 'password6', 2),  -- student Sophia Anderson
    (10, '205', 'password7', 2);  -- student James Martinez

-- 插入管理员数据
INSERT INTO users (id, username, password, roleID) VALUES
    (11, 'admin', 'password8', 3);  -- admin

-- 插入样例数据到 teacher_room 表
INSERT INTO teacher_room (roomID, roomName, deptID) VALUES
    (101, 'Room A', 501),
    (102, 'Room B', 502),
    (103, 'Room C', 503),
    (104, 'Room D', 504),
    (105, 'Room E', 505);

-- 插入样例数据到 teacher 表
INSERT INTO teacher (teachID, teachName, teachSex, teachAge, degree, title, teachYear, roomID, nickname, signature, email, phone, qq) VALUES
    (101, 'John Doe', 'Male', 35, 'Ph.D.', 'Professor', 10, 101, 'Johnny', 'Knowledge is power!', 'john.doe@example.com', '111-222-3333', '123456789'),
    (102, 'Jane Smith', 'Female', 40, 'Masters', 'Associate Professor', 8, 102, 'Janie', 'Teaching is a passion!', 'jane.smith@example.com', '222-333-4444', '234567890'),
    (103, 'Alice Johnson', 'Female', 38, 'Ph.D.', 'Professor', 12, 103, 'Ally', 'Never stop learning!', 'alice.johnson@example.com', '333-444-5555', '345678901'),
    (104, 'Bob Brown', 'Male', 45, 'Ph.D.', 'Professor', 15, 104, 'Bobby', 'Strive for excellence!', 'bob.brown@example.com', '444-555-6666', '456789012'),
    (105, 'Emily Williams', 'Female', 37, 'Masters', 'Associate Professor', 9, 105, 'Em', 'Inspire and be inspired!', 'emily.williams@example.com', '555-666-7777', '567890123');

-- 插入样例数据到 student 表
INSERT INTO student (studentID, studentName, studentSex, studentAge, markYear, classID, nickname, signature, email, phone, qq) VALUES
    (201, 'Michael Johnson', 'Male', 20, 2018, 301, 'Mike', 'Keep pushing!', 'michael.johnson@example.com', '123-456-7890', '123456789'),
    (202, 'Jessica Miller', 'Female', 22, 2017, 302, 'Jess', 'Dream big!', 'jessica.miller@example.com', '234-567-8901', '234567890'),
    (203, 'David Wilson', 'Male', 21, 2019, 301, 'Dave', 'Stay positive!', 'david.wilson@example.com', '345-678-9012', '345678901'),
    (204, 'Sophia Anderson', 'Female', 23, 2016, 302, 'Sophie', 'Be yourself!', 'sophia.anderson@example.com', '456-789-0123', '456789012'),
    (205, 'James Martinez', 'Male', 20, 2018, 303, 'Jamie', 'Never give up!', 'james.martinez@example.com', '567-890-1234', '567890123');


-- 插入样例数据到 timeslot 表
INSERT INTO timeslot (slotID, startTime, endTime, dayOfWeek) VALUES
    (1, 800, 930, 1),  -- Monday 8:00 - 9:30
    (2, 1000, 1130, 1), -- Monday 10:00 - 11:30
    (3, 1300, 1430, 2), -- Tuesday 13:00 - 14:30
    (4, 900, 1030, 3),  -- Wednesday 9:00 - 10:30
    (5, 1100, 1230, 3), -- Wednesday 11:00 - 12:30
    (6, 1400, 1530, 4),  -- Thursday 14:00 - 15:30
    (7, 1500, 1630, 4),  -- Thursday 15:00 - 16:30
    (8, 900, 1030, 5),  -- Friday 9:00 - 10:30
    (9, 1100, 1230, 5); -- Friday 11:00 - 12:30

-- 插入样例数据到 course 表
INSERT INTO course (courseID, courseName, hours, credit, cpno, teachID, slotID) VALUES
    (601, 'Introduction to Computer Science', 40, 4, NULL, 101, 1),
    (602, 'Engineering Mathematics', 40, 4, NULL, 102, 3),
    (603, 'Biology 101', 40, 3, NULL, 103, 4),
    (604, 'Business Management', 40, 3, NULL, 104, 2),
    (605, 'Introduction to Psychology', 40, 3, NULL, 105, 5),
    (606, 'Advanced Programming', 40, 4, NULL, 101, 2),
    (607, 'Calculus I', 40, 4, NULL, 102, 4),
    (608, 'Genetics', 40, 3, NULL, 103, 5),
    (609, 'Marketing Principles', 40, 3, NULL, 104, 6),
    (610, 'Abnormal Psychology', 40, 3, NULL, 105, 7),
    (611, 'Data Structures', 40, 4, NULL, 101, 6),
    (612, 'Physics I', 40, 4, NULL, 102, 7),
    (613, 'Organic Chemistry', 40, 3, NULL, 103, 1),
    (614, 'Financial Accounting', 40, 3, NULL, 104, 3),
    (615, 'Cognitive Psychology', 40, 3, NULL, 105, 8),
    (616, 'Machine Learning', 40, 4, NULL, 101, 9),
    (617, 'Thermodynamics', 40, 4, NULL, 102, 8),
    (618, 'Microbiology', 40, 3, NULL, 103, 9),
    (619, 'Human Resources Management', 40, 3, NULL, 104, 7),
    (620, 'Developmental Psychology', 40, 3, NULL, 105, 9);

-- 插入样例数据到 takes 表
INSERT INTO takes (studentID, courseID, grade) VALUES
    (201, 601, 90),
    (201, 606, 85),
    (201, 602, 88),
    (201, 607, 92),
    (201, 603, 87),
    (201, 611, 91),
    (201, 616, 94),
    (202, 602, 85),
    (202, 607, 80),
    (202, 604, 88),
    (202, 609, 90),
    (202, 605, 92),
    (202, 612, 89),
    (202, 617, 91),
    (202, 620, 88),
    (203, 603, 88),
    (203, 608, 82),
    (203, 601, 85),
    (203, 606, 87),
    (203, 604, 89),
    (203, 613, 86),
    (203, 618, 90),
    (204, 604, 82),
    (204, 601, 90),
    (204, 605, 88),
    (204, 609, 91),
    (204, 603, 85),
    (204, 614, 87),
    (204, 619, 89),
    (205, 605, 87),
    (205, 608, 86),
    (205, 602, 89),
    (205, 607, 85),
    (205, 601, 88),
    (205, 615, 91),
    (205, 620, 90);

-- 插入样例数据到 teaches 表
INSERT INTO teaches (teachID, courseID, startTime, endTime) VALUES
    (101, 601, '2024-09-01 08:00:00', '2024-12-20 09:30:00'),
    (101, 606, '2024-09-01 10:00:00', '2024-12-20 11:30:00'),
    (101, 611, '2024-09-01 13:00:00', '2024-12-20 14:30:00'),
    (101, 616, '2024-09-01 15:00:00', '2024-12-20 16:30:00'),
    (101, 620, '2024-09-01 17:00:00', '2024-12-20 18:30:00'),
    (102, 602, '2024-09-02 08:00:00', '2024-12-20 09:30:00'),
    (102, 607, '2024-09-02 10:00:00', '2024-12-20 11:30:00'),
    (102, 612, '2024-09-02 13:00:00', '2024-12-20 14:30:00'),
    (102, 617, '2024-09-02 15:00:00', '2024-12-20 16:30:00'),
    (102, 618, '2024-09-02 17:00:00', '2024-12-20 18:30:00'),
    (103, 603, '2024-09-03 08:00:00', '2024-12-20 09:30:00'),
    (103, 608, '2024-09-03 10:00:00', '2024-12-20 11:30:00'),
    (103, 613, '2024-09-03 13:00:00', '2024-12-20 14:30:00'),
    (103, 618, '2024-09-03 15:00:00', '2024-12-20 16:30:00'),
    (103, 619, '2024-09-03 17:00:00', '2024-12-20 18:30:00'),
    (104, 604, '2024-09-04 08:00:00', '2024-12-20 09:30:00'),
    (104, 609, '2024-09-04 10:00:00', '2024-12-20 11:30:00'),
    (104, 614, '2024-09-04 13:00:00', '2024-12-20 14:30:00'),
    (104, 619, '2024-09-04 15:00:00', '2024-12-20 16:30:00'),
    (104, 620, '2024-09-04 17:00:00', '2024-12-20 18:30:00'),
    (105, 605, '2024-09-05 08:00:00', '2024-12-20 09:30:00'),
    (105, 610, '2024-09-05 10:00:00', '2024-12-20 11:30:00'),
    (105, 615, '2024-09-05 13:00:00', '2024-12-20 14:30:00'),
    (105, 616, '2024-09-05 15:00:00', '2024-12-20 16:30:00'),
    (105, 617, '2024-09-05 17:00:00', '2024-12-20 18:30:00');
