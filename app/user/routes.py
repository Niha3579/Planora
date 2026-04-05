from flask import render_template
from app.user import user_bp
from flask_login import login_required

@user_bp.route('/')
@login_required
def index():
    return render_template('user/index.html')
