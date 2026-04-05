from flask import render_template, request, redirect, url_for, flash
from app.admin import admin_bp
from flask_login import login_required
from app.auth.decorators import admin_required
from app.extensions import db
from app.models import Event

@admin_bp.route('/')
@login_required
@admin_required
def index():
    events = Event.query.all()
    return render_template('admin/dashboard.html', events=events)

@admin_bp.route('/event/new', methods=['GET', 'POST'])
@login_required
@admin_required
def create_event():
    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description')
        category = request.form.get('category')
        image_url = request.form.get('image_url')
        max_capacity = request.form.get('capacity')
        
        event = Event(title=title, description=description, category=category, image_url=image_url, max_capacity=int(max_capacity))
        db.session.add(event)
        db.session.commit()
        flash('Event created successfully!')
        return redirect(url_for('admin.index'))
    return render_template('admin/manage_event.html', event=None)

@admin_bp.route('/event/<int:event_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_event(event_id):
    event = Event.query.get_or_404(event_id)
    if request.method == 'POST':
        event.title = request.form.get('title')
        event.description = request.form.get('description')
        event.category = request.form.get('category')
        event.image_url = request.form.get('image_url')
        event.max_capacity = int(request.form.get('capacity'))
        db.session.commit()
        flash('Event updated successfully!')
        return redirect(url_for('admin.index'))
    return render_template('admin/manage_event.html', event=event)

@admin_bp.route('/event/<int:event_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_event(event_id):
    event = Event.query.get_or_404(event_id)
    db.session.delete(event)
    db.session.commit()
    flash('Event deleted successfully!')
    return redirect(url_for('admin.index'))
