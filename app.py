# app.py
from flask import Flask, session, redirect, url_for, jsonify, request,render_template
from functools import wraps
from admin import admin_bp
from teacher import teacher_bp
from student import student_bp
from utils import *

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # 设置用于加密会话数据的密钥

# 登录检查装饰器和角色检查装饰器...

# 注册蓝图
app.register_blueprint(admin_bp)
app.register_blueprint(teacher_bp)
app.register_blueprint(student_bp)

# 主页重定向
@app.route('/',methods=['GET'])
def index():
    # 检查用户是否已经登录
    if 'username' in session:
        # 如果用户已经登录，根据角色重定向到相应的主页
        if session['role'] == 'admin':
            return render_template('admin.html')
        elif session['role'] == 'teacher':
            return render_template('teacher.html')
        elif session['role'] == 'student':
            return render_template('student.html')
    # 如果用户未登录，则返回登录页面
    return render_template('login.html')

    
# 登录路由
@app.route('/login', methods=['POST'])
def login():
     # 检查用户是否已经登录
    if 'username' in session:
        # 如果用户已经登录，则返回相应的角色信息
        return jsonify({'success': True, 'message': 'User already logged in', 'role': session['role']})

    # 从请求中获取用户名和密码
    data = request.json
    username = data.get('username')
    password = data.get('password')
    
    # 连接数据库
    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            # 查询数据库中是否存在该用户并验证密码
            sql = f"SELECT role FROM user_roles WHERE username = '{username}' AND password = '{password}'"
            cursor.execute(sql)
            user = cursor.fetchone()

            if user:
                # 用户名和密码匹配，将用户名和角色存储到会话中，表示用户已登录
                session['username'] = username
                session['role'] = user['role']  # 存储角色信息
                print(username+password+user['role'])
                return jsonify({'success': True, 'message': 'Login successful', 'role': user['role']})
            else:
                # 用户名或密码不匹配
                return jsonify({'success': False, 'message': 'Invalid username or password'})
    except Exception as e:
        # 如果发生异常，返回错误信息
        return jsonify({'success': False, 'message': str(e)})
    finally:
        # 最后关闭数据库连接
        connection.close()

@app.route('/logout', methods=['POST'])
def logout():
    try:
        # 检查用户是否已经登录
        if 'username' in session:
            # 清除用户的 session 数据
            session.pop('username', None)
            session.pop('role', None)
            # 返回成功消息
            return jsonify({'success': True, 'message': 'Logout successful'})
        else:
            # 用户未登录，返回失败消息
            return jsonify({'success': False, 'message': 'User not logged in'})
    except Exception as e:
        # 如果发生异常，返回错误信息
        return jsonify({'success': False, 'message': str(e)})
    
if __name__ == '__main__':
    app.run(debug=True)
