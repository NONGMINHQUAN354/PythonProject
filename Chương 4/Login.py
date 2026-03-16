"""
Ứng dụng Flask chính.
- Đăng ký 2 Blueprint: auth (xác thực) và articles (bài viết).
- Minh họa namespacing: route thuộc mỗi Blueprint có prefix riêng.
"""
from flask import Flask, render_template, session, redirect, url_for
from auth import auth_bp       # import Blueprint 'auth'
from articles import articles_bp  # import Blueprint 'articles'

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'Today_Im_Sad'  # cần cho flash/session
    # Đăng ký các blueprint
    app.register_blueprint(auth_bp)
    app.register_blueprint(articles_bp)

    @app.route('/')
    def index():
        # Trang chủ đơn giản, dùng base.html với điều hướng
        return render_template('base.html')
    return app

# Hỗ trợ chạy trực tiếp bằng python app.py
if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)