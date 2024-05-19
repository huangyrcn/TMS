-- 创建 roles 表
CREATE TABLE roles (
    roleID INT AUTO_INCREMENT PRIMARY KEY,
    roleName VARCHAR(255) UNIQUE
);

-- 创建 users 表
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(255) UNIQUE,
    password VARCHAR(255),
    roleID INT,
    FOREIGN KEY (roleID) REFERENCES roles (roleID)
);

-- 创建 department 表
CREATE TABLE department (
    deptID INT PRIMARY KEY,
    deptName VARCHAR(255),
    stuName VARCHAR(255)
);

-- 创建 major 表
CREATE TABLE major (
    majorID INT PRIMARY KEY,
    majorName VARCHAR(255),
    deptID INT,
    FOREIGN KEY (deptID) REFERENCES department (deptID)
);

-- 创建 class 表
CREATE TABLE class (
    classID INT PRIMARY KEY,
    className VARCHAR(255),
    majorID INT,
    FOREIGN KEY (majorID) REFERENCES major (majorID)
);

-- 创建 teacher_room 表
CREATE TABLE teacher_room (
    roomID INT PRIMARY KEY,
    roomName VARCHAR(255),
    deptID INT,
    FOREIGN KEY (deptID) REFERENCES department (deptID)
);

-- 创建 teacher 表
CREATE TABLE teacher (
    teachID INT PRIMARY KEY,
    teachName VARCHAR(255),
    teachSex VARCHAR(10),
    teachAge INT,
    degree VARCHAR(50),
    title VARCHAR(50),
    teachYear INT,
    roomID INT,
    nickname VARCHAR(255),
    signature VARCHAR(255),
    email VARCHAR(255),
    phone VARCHAR(20),
    qq VARCHAR(20),
    FOREIGN KEY (roomID) REFERENCES teacher_room (roomID)
);

-- 创建 student 表
CREATE TABLE student (
    studentID INT PRIMARY KEY,
    studentName VARCHAR(255),
    studentSex VARCHAR(10),
    studentAge INT,
    markYear INT,
    classID INT,
    nickname VARCHAR(255),
    signature VARCHAR(255),
    email VARCHAR(255),
    phone VARCHAR(20),
    qq VARCHAR(20),
    FOREIGN KEY (classID) REFERENCES class (classID)
);
-- 创建 timeslot 表
CREATE TABLE timeslot (
    slotID INT AUTO_INCREMENT PRIMARY KEY,
    startTime INT,
    endTime INT,
    dayOfWeek INT
);
-- 创建 course 表
CREATE TABLE course (
    courseID INT PRIMARY KEY,
    courseName VARCHAR(255),
    hours INT,
    credit INT,
    cpno INT,
    teachID INT,
    slotID INT,
    FOREIGN KEY (teachID) REFERENCES teacher (teachID),
    FOREIGN KEY (slotID) REFERENCES timeslot (slotID)
);

-- 创建 takes 表
CREATE TABLE takes (
    studentID INT,
    courseID INT,
    grade INT,
    PRIMARY KEY (studentID, courseID),
    FOREIGN KEY (studentID) REFERENCES student (studentID),
    FOREIGN KEY (courseID) REFERENCES course (courseID)
);

-- 创建 teaches 表
CREATE TABLE teaches (
    teachID INT,
    courseID INT,
    startTime DATETIME,
    endTime DATETIME,
    PRIMARY KEY (teachID, courseID),
    FOREIGN KEY (teachID) REFERENCES teacher (teachID),
    FOREIGN KEY (courseID) REFERENCES course (courseID)
);
