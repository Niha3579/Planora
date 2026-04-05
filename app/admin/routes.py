from flask import render_template
from app.admin import admin_bp
from flask_login import login_required
from app.auth.decorators import admin_required

@admin_bp.route('/')
@login_required
@admin_required
def index():
    return render_template('admin/dashboard.html')
