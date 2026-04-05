from flask import render_template
from app.auth import auth_bp

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    return render_template('auth/login.html')

@auth_bp.route('/signup', methods=['GET', 'POST'])
def signup():
    return render_template('auth/signup.html')
