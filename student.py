from flask import Blueprint, render_template, session, abort, jsonify, request
from functools import wraps
from utils import role_required, login_required, get_db_connection

student_bp = Blueprint('student', __name__)

def check_conflicts(courses):
    conflicts = []
    for i in range(len(courses)):
        for j in range(i + 1, len(courses)):
            if courses[i]['day'] == courses[j]['day']:
                if (courses[i]['timeslot_startTime'] < courses[j]['timeslot_endTime'] and
                    courses[i]['timeslot_endTime'] > courses[j]['timeslot_startTime']):
                    conflicts.append((courses[i], courses[j]))
    return conflicts

@student_bp.route('/student')
@login_required
@role_required('student')
def student_home():
    return render_template('student.html')

@student_bp.route('/student/profile', methods=['GET'])
@login_required
@role_required('student')
def student_info():
    if 'username' not in session:
        abort(403)

    student_id = session['username']

    try:
        connection = get_db_connection()
        with connection.cursor() as cursor:
            sql_query = "SELECT * FROM student_details WHERE studentID = %s"
            cursor.execute(sql_query, (student_id,))
            student_details = cursor.fetchone()

            if student_details:
                return render_template('student_profile.html', student_details=student_details)
            else:
                return jsonify({'success': False, 'message': 'Student not found'}), 404
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500
    finally:
        connection.close()
# 更新学生信息
@student_bp.route('/student/profile/update', methods=['POST'])
@login_required
@role_required('student')
def update_student_profile():
    if 'username' not in session:
        abort(403)

    student_id = session['username']
    updates = request.json

    try:
        connection = get_db_connection()
        with connection.cursor() as cursor:
            update_queries = []
            update_values = []

            for field, value in updates.items():
                update_queries.append(f"{field} = %s")
                update_values.append(value)

            update_values.append(student_id)
            update_query = f"UPDATE student SET {', '.join(update_queries)} WHERE studentID = %s"
            cursor.execute(update_query, update_values)
            connection.commit()

        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500
    finally:
        connection.close()


@student_bp.route('/student/Courses', methods=['GET'])
@login_required
@role_required('student')
def get_student_courses():
    if 'username' not in session:
        abort(403)

    student_id = session['username']

    try:
        connection = get_db_connection()
        with connection.cursor() as cursor:
            sql_query = """
                SELECT student_courses.*
                FROM student_courses
                WHERE studentID = %s
            """
            cursor.execute(sql_query, (student_id,))
            courses = cursor.fetchall()

            student_name = courses[0]['studentName'] if courses else 'Student'
            conflicts = check_conflicts(courses)
            conflict_ids = {course['courseID'] for conflict in conflicts for course in conflict}

            return render_template('student_courses.html', student_name=student_name, courses=courses, conflicts=conflicts, conflict_ids=conflict_ids)
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500
    finally:
        connection.close()

@student_bp.route('/student/selectCourses', methods=['GET', 'POST'])
@login_required
@role_required('student')
def select_courses():
    if request.method == 'GET':
        if 'username' not in session:
            abort(403)

        student_id = session['username']

        try:
            connection = get_db_connection()
            with connection.cursor() as cursor:
                all_courses_query = """
                    SELECT course.courseID, course.courseName, course.hours, course.credit, course.teachID, course.slotID, 
                           timeslot.startTime, timeslot.endTime, timeslot.dayOfWeek
                    FROM course
                    JOIN timeslot ON course.slotID = timeslot.slotID
                    WHERE course.courseID NOT IN (
                        SELECT courseID FROM takes WHERE studentID = %s
                    )
                """
                cursor.execute(all_courses_query, (student_id,))
                all_courses = cursor.fetchall()

                selected_courses_query = """
                    SELECT student_courses.*
                    FROM student_courses
                    WHERE studentID = %s
                """
                cursor.execute(selected_courses_query, (student_id,))
                selected_courses = cursor.fetchall()

                return render_template('select_courses.html', all_courses=all_courses, selected_courses=selected_courses)
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500
        finally:
            connection.close()

    if request.method == 'POST':
        data = request.json
        selected_course_ids = data.get('courseIDs', [])

        if 'username' not in session:
            abort(403)

        student_id = session['username']

        try:
            connection = get_db_connection()
            with connection.cursor() as cursor:
                for course_id in selected_course_ids:
                    insert_query = """
                        INSERT INTO takes (studentID, courseID)
                        VALUES (%s, %s)
                    """
                    cursor.execute(insert_query, (student_id, course_id))

                connection.commit()
                return jsonify({'success': True, 'message': 'Courses selected successfully'})
        except Exception as e:
            return jsonify({'success': False, 'message': str(e)}), 500
        finally:
            connection.close()

@student_bp.route('/student/dropCourse', methods=['POST'])
@login_required
@role_required('student')
def drop_course():
    data = request.json
    course_id = data.get('courseID')

    if 'username' not in session:
        abort(403)

    student_id = session['username']

    try:
        connection = get_db_connection()
        with connection.cursor() as cursor:
            delete_query = """
                DELETE FROM takes
                WHERE studentID = %s AND courseID = %s
            """
            cursor.execute(delete_query, (student_id, course_id))

        connection.commit()
        return jsonify({'success': True, 'message': 'Course dropped successfully'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500
    finally:
        connection.close()

