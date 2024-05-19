# admin.py
from flask import Blueprint, jsonify, render_template, request, session, abort
import pymysql.cursors
from functools import wraps
from utils import get_db_connection, role_required, login_required, get_keys_info

admin_bp = Blueprint('admin', __name__)

# 管理员首页
@admin_bp.route('/admin')
@login_required
@role_required('admin')
def admin_home():
    return render_template('admin.html')

# 获取表的数据
@admin_bp.route('/admin/<table_name>', methods=['GET'])
@login_required
@role_required('admin')
def get_table_data(table_name):
    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            sql = f"SELECT * FROM {table_name}"
            cursor.execute(sql)
            result = cursor.fetchall()

            # 获取列名
            cursor.execute(f"SHOW COLUMNS FROM {table_name}")
            columns = [row['Field'] for row in cursor.fetchall()]

            return jsonify({
                'column_names': columns,
                'data': result,
                'table_name': table_name
            })
    except Exception as e:
        return jsonify({'error': str(e)})
    finally:
        connection.close()

# 更新数据
@admin_bp.route('/admin/update-data/<table_name>', methods=['POST'])
@login_required
@role_required('admin')
def update_data(table_name):
    data = request.json
    original_data = data['original_data']
    updated_data = data['updated_data']
    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            set_clause = ', '.join([f"{key} = '{value}'" for key, value in updated_data.items()])
            where_clause = ' AND '.join([f"{key} = '{value}'" for key, value in original_data.items()])
            sql = f"UPDATE {table_name} SET {set_clause} WHERE {where_clause}"
            cursor.execute(sql)
            connection.commit()
            return jsonify({'success': True, 'message': 'Data updated successfully'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})
    finally:
        connection.close()

# 删除数据
@admin_bp.route('/admin/delete-data/<table_name>', methods=['POST'])
@login_required
@role_required('admin')
def delete_data(table_name):
    data = request.json
    original_data = data['original_data']
    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            where_clause = ' AND '.join([f"{key} = '{value}'" for key, value in original_data.items()])
            sql = f"DELETE FROM {table_name} WHERE {where_clause}"
            cursor.execute(sql)
            connection.commit()
            return jsonify({'success': True, 'message': 'Row deleted successfully'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})
    finally:
        connection.close()

# 获取表的主键和外键信息
@admin_bp.route('/admin/keys-info/<table_name>', methods=['GET'])
@login_required
@role_required('admin')
def keys_info(table_name):
    keys_info = get_keys_info(table_name)
    return keys_info

@admin_bp.route('/admin/query-data/<table_name>/<column_name>')
def query_data(table_name, column_name):
    try:
        # 获取数据库连接
        connection = get_db_connection()
        with connection.cursor() as cursor:
            # 构造 SQL 查询语句
            sql = f"SELECT `{column_name}` FROM `{table_name}`"
            # 执行 SQL 查询
            cursor.execute(sql)
            # 获取查询结果
            result = cursor.fetchall()
            print(table_name+column_name)
            # 提取查询结果中指定列的数值
            column_data = [row[column_name] for row in result]
            print(column_data)
            # 返回查询结果
            return jsonify({'column_name': column_name, 'data': column_data})  # 包含列名的数据
    except Exception as e:
        # 如果发生异常，返回错误信息
        return jsonify({'error': str(e)})
    finally:
        # 最后关闭数据库连接
        connection.close()
