from flask import Blueprint, render_template, session, abort, request, jsonify
from functools import wraps
from utils import role_required, login_required, get_db_connection

teacher_bp = Blueprint('teacher', __name__)

# 老师首页
@teacher_bp.route('/teacher')
@login_required
@role_required('teacher')
def teacher_home():
    return render_template('teacher.html')

# 教师个人信息页面
@teacher_bp.route('/teacher/profile')
@login_required
@role_required('teacher')
def teacher_profile():
    if 'username' not in session:
        abort(403)

    teachID = session['username']

    try:
        conn = get_db_connection()
        with conn.cursor() as cursor:
            sql_query = "SELECT * FROM teacher_details WHERE teachID = %s"
            cursor.execute(sql_query, (teachID,))
            teacher_info = cursor.fetchone()

            if teacher_info:
                return render_template('teacher_profile.html', teacher_info=teacher_info)
            else:
                return jsonify({'success': False, 'message': 'Teacher not found'}), 404
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500
    finally:
        conn.close()

# 更新教师信息
@teacher_bp.route('/teacher/profile/update', methods=['POST'])
@login_required
@role_required('teacher')
def update_teacher_profile():
    if 'username' not in session:
        abort(403)

    teachID = session['username']
    updates = request.json

    try:
        conn = get_db_connection()
        with conn.cursor() as cursor:
            update_queries = []
            update_values = []

            for field, value in updates.items():
                update_queries.append(f"{field} = %s")
                update_values.append(value)

            update_values.append(teachID)
            update_query = f"UPDATE teacher SET {', '.join(update_queries)} WHERE teachID = %s"
            cursor.execute(update_query, update_values)
            conn.commit()

        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500
    finally:
        conn.close()

# 教师课程页面

# 教师课程页面
@teacher_bp.route('/teacher/course', methods=['GET'])
@login_required
@role_required('teacher')
def teacher_courses():
    if 'username' not in session:
        abort(403)

    teachID = session['username']

    try:
        conn = get_db_connection()
        with conn.cursor() as cursor:
            sql_query = """
            SELECT 
                courseName, 
                className, 
                startTime, 
                endTime,
                dayOfWeek
            FROM 
                teacher_courses
            WHERE 
                teachID = %s
            """
            cursor.execute(sql_query, (teachID,))
            courses = cursor.fetchall()

            if courses:
                return render_template('teacher_course.html', teacher_name=teachID, courses=courses)
            else:
                return jsonify({'success': False, 'message': 'No courses found'}), 404
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500
    finally:
        conn.close()



        
# 教师班级页面


# 教师班级页面
@teacher_bp.route('/teacher/class', methods=['GET'])
@login_required
@role_required('teacher')
def teacher_classes():
    if 'username' not in session:
        abort(403)

    teachID = session['username']

    try:
        conn = get_db_connection()
        with conn.cursor() as cursor:
            # 获取教师所教的所有课程和班级
            sql_query = """
            SELECT 
                courseID, 
                courseName, 
                classID, 
                className
            FROM 
                teacher_courses
            WHERE 
                teachID = %s
            """
            cursor.execute(sql_query, (teachID,))
            data = cursor.fetchall()

            courses = {}
            for row in data:
                courseID = row['courseID']
                if courseID not in courses:
                    courses[courseID] = {'courseName': row['courseName'], 'classes': []}
                class_info = {'classID': row['classID'], 'className': row['className']}
                if class_info not in courses[courseID]['classes']:
                    courses[courseID]['classes'].append(class_info)

            courses = [{'courseID': courseID, 'courseName': course['courseName'], 'classes': course['classes']} for courseID, course in courses.items()]

            if courses:
                return render_template('teacher_class.html', courses=courses)
            else:
                return jsonify({'success': False, 'message': 'No classes found'}), 404
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500
    finally:
        conn.close()

@teacher_bp.route('/teacher/class/<int:course_id>/<int:class_id>', methods=['GET'])
@login_required
@role_required('teacher')
def get_class_info(course_id, class_id):
    if 'username' not in session:
        abort(403)

    teachID = session['username']

    try:
        conn = get_db_connection()
        with conn.cursor() as cursor:
            # 获取指定班级的信息
            sql_query = """
            SELECT 
                studentName, 
                studentID,
                courseName, 
                grade, 
                startTime, 
                endTime,
                dayOfWeek,
                className,
                courseID
            FROM 
                teacher_courses
            WHERE 
                teachID = %s AND courseID = %s AND classID = %s
            """
            cursor.execute(sql_query, (teachID, course_id, class_id))
            courses = cursor.fetchall()

            if courses:
                return jsonify({'success': True, 'className': courses[0]['className'], 'courses': courses})
            else:
                return jsonify({'success': False, 'message': 'No courses found for this class'}), 404
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500
    finally:
        conn.close()


@teacher_bp.route('/teacher/update-grade', methods=['POST'])
@login_required
@role_required('teacher')
def update_grade():
    data = request.json
    print(data)
    studentID = data['studentID']
    courseID = data['courseID']
    newGrade = data['grade']

    try:
        conn = get_db_connection()
        with conn.cursor() as cursor:
            # 更新成绩
            sql_query = """
            UPDATE takes
            SET grade = %s
            WHERE studentID = %s AND courseID = %s
            """
            cursor.execute(sql_query, (newGrade, studentID, courseID))
            conn.commit()

        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500
    finally:
        conn.close()