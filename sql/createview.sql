-- 创建 teacher_course_info 视图
CREATE VIEW teacher_course_info AS
SELECT 
    teacher.teachID, 
    teachName, 
    courseName, 
    startTime, 
    endTime, 
    hours
FROM 
    teacher
JOIN 
    teaches ON teacher.teachID = teaches.teachID
JOIN 
    course ON course.courseID = teaches.courseID;

-- 创建 teacher_details 视图
CREATE VIEW teacher_details AS
SELECT 
    teacher.teachID, 
    teacher.teachName, 
    teacher.teachSex, 
    teacher.teachAge, 
    teacher.degree, 
    teacher.title, 
    teacher.teachYear, 
    teacher_room.roomName, 
    department.deptName, 
    department.stuName,
    teacher.nickname,        -- 新增字段
    teacher.signature,       -- 新增字段
    teacher.email,           -- 新增字段
    teacher.phone,           -- 新增字段
    teacher.qq               -- 新增字段
FROM 
    teacher
JOIN 
    teacher_room ON teacher.roomID = teacher_room.roomID
JOIN 
    department ON teacher_room.deptID = department.deptID;

-- 创建 teacher_courses 视图
CREATE VIEW teacher_courses AS
SELECT 
    teacher.teachID, 
    student.studentName, 
     student.studentID,
    class.className, 
    course.courseName, 
    course.courseID,
    class.classID,
    teacher.teachName, 
    takes.grade, 
    timeslot.startTime, 
    timeslot.endTime,
    timeslot.dayOfWeek
FROM 
    student
JOIN 
    class ON student.classID = class.classID
JOIN 
    takes ON student.studentID = takes.studentID
JOIN 
    course ON takes.courseID = course.courseID
JOIN 
    teacher ON course.teachID = teacher.teachID
JOIN 
    teaches ON teacher.teachID = teaches.teachID AND teaches.courseID = course.courseID
JOIN 
    timeslot ON course.slotID = timeslot.slotID;


-- 创建 student_details 视图
CREATE VIEW student_details AS
SELECT 
    student.studentID, 
    student.studentName, 
    student.studentSex, 
    student.studentAge, 
    student.markYear, 
    class.className, 
    major.majorName, 
    department.deptName, 
    department.stuName,
    student.nickname,        -- 新增字段
    student.signature,       -- 新增字段
    student.email,           -- 新增字段
    student.phone,           -- 新增字段
    student.qq               -- 新增字段
FROM 
    student
JOIN 
    class ON student.classID = class.classID
JOIN 
    major ON class.majorID = major.majorID
JOIN 
    department ON major.deptID = department.deptID;


-- 修改 student_courses 视图
CREATE VIEW student_courses AS
SELECT 
    student.studentID, 
    student.studentName, 
    class.className, 
    course.courseName,
    course.courseID,
    teacher.teachName, 
    takes.grade, 
    timeslot.startTime AS timeslot_startTime,
    timeslot.endTime AS timeslot_endTime,
    timeslot.dayOfWeek AS day
FROM 
    student
JOIN 
    class ON student.classID = class.classID
JOIN 
    takes ON student.studentID = takes.studentID
JOIN 
    course ON takes.courseID = course.courseID
JOIN 
    teacher ON course.teachID = teacher.teachID
JOIN 
    teaches ON teacher.teachID = teaches.teachID AND teaches.courseID = course.courseID
JOIN 
    timeslot ON course.slotID = timeslot.slotID;

CREATE VIEW user_roles AS
SELECT 
    u.id AS user_id,
    u.username,
    u.password,
    r.roleID,
    r.roleName AS role
FROM 
    users u
JOIN 
    roles r ON u.roleID = r.roleID;
