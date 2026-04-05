from flask import render_template, request, redirect, url_for, flash
from app.user import user_bp
from flask_login import login_required, current_user
from app.models import Event, Booking
from app.extensions import db

@user_bp.route('/')
def index():
    events = Event.query.all()
    return render_template('user/index.html', events=events)

@user_bp.route('/book/<int:event_id>', methods=['POST'])
@login_required
def book(event_id):
    event = Event.query.get_or_404(event_id)
    if event.current_capacity < event.max_capacity:
        existing = Booking.query.filter_by(user_id=current_user.id, event_id=event.id).first()
        if existing:
            flash('You have already booked this event!', 'error')
        else:
            booking = Booking(user_id=current_user.id, event_id=event.id)
            event.current_capacity += 1
            db.session.add(booking)
            db.session.commit()
            flash('Booking successful!', 'success')
    else:
        flash('Event is securely booked out.', 'error')
    return redirect(url_for('user.index'))
