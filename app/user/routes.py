from flask import render_template
from app.user import user_bp

@user_bp.route('/')
def index():
    return render_template('user/index.html')
