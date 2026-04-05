import click
from flask.cli import with_appcontext
from app.extensions import db
from app.models import User

@click.command('create-admin')
@click.argument('email')
@with_appcontext
def create_admin(email):
    """Promotes a given user email to admin."""
    user = User.query.filter_by(email=email).first()
    if user:
        user.role = 'admin'
        db.session.commit()
        click.echo(f"Success! {email} is now an admin.")
    else:
        click.echo(f"Error: User with email {email} not found.")

def init_app(app):
    app.cli.add_command(create_admin)
