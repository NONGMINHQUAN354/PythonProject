"""
Các view cho chức năng xác thực người dùng.
- /auth/login (GET/POST): minh họa form đăng nhập và flash message.
"""

from flask import render_template, request, redirect, url_for, flash
from . import auth_bp
from flask import session

@auth_bp.route('/logout')
def logout():
    session.pop('ss_username', None)
    return redirect(url_for('index'))

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    # GET: hiển thị form; POST: kiểm tra đơn giản và flash thông báo
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        session['ss_username'] = username
        password = request.form.get('password', '')
        session['ss_password'] = password
        # Giả lập xác thực: admin/password
        if username == 'admin' and password == 'password':
            flash('Đăng nhập thành công! Chào, admin.', 'success')
            return redirect(url_for('index'))
        flash('Sai tên đăng nhập hoặc mật khẩu.', 'danger')
    return render_template('login.html')