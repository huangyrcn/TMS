# utils.py
from flask import jsonify
import pymysql.cursors
from functools import wraps
from flask import session, redirect, url_for, abort

# 登录检查装饰器
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'username' not in session:
            return redirect(url_for('index'))
        return f(*args, **kwargs)
    return decorated_function

# 角色检查装饰器
def role_required(role):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if 'role' not in session or session['role'] != role:
                return abort(403)
            return f(*args, **kwargs)
        return decorated_function
    return decorator
# 数据库连接函数
def get_db_connection():
    db_config = {
        'host': '127.0.0.1',
        'user': 'luca',
        'password': '0608',
        'db': 'teaching_management_system',
        'charset': 'utf8mb4',
        'cursorclass': pymysql.cursors.DictCursor
    }
    return pymysql.connect(**db_config)

# 获取表的主键和外键信息
def get_keys_info(table_name):
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        # 查询主键信息
        cursor.execute(f"SHOW KEYS FROM {table_name} WHERE Key_name = 'PRIMARY'")
        primary_keys = [row['Column_name'] for row in cursor.fetchall()]

        # 查询外键信息
        cursor.execute(f"SELECT COLUMN_NAME, REFERENCED_TABLE_NAME, REFERENCED_COLUMN_NAME FROM INFORMATION_SCHEMA.KEY_COLUMN_USAGE WHERE TABLE_NAME = '{table_name}' AND REFERENCED_TABLE_NAME IS NOT NULL")
        foreign_keys_info = cursor.fetchall()

        # 构建外键信息字典
        foreign_keys = {}
        for fk_info in foreign_keys_info:
            column_name = fk_info['COLUMN_NAME']
            referenced_table_name = fk_info['REFERENCED_TABLE_NAME']
            referenced_column_name = fk_info['REFERENCED_COLUMN_NAME']
            foreign_keys[column_name] = {
                'referenced_table': referenced_table_name,
                'referenced_column': referenced_column_name
            }

        cursor.close()
        connection.close()

        # 返回 JSON 格式的主键和外键信息
        return {
            'primary_keys': primary_keys,
            'foreign_keys': foreign_keys
        }

    except Exception as e:
        # 如果发生异常，返回错误信息
        return {'error': str(e)}
    finally:
        # 确保在函数结束时关闭数据库连接
        if 'connection' in locals() and connection.open:
            connection.close()

# 检查数据是否有变化
def has_data_changed(originalData, updatedData):
    for key in updatedData:
        if updatedData[key] != originalData[key]:
            return True
    return False


