from app import app, db
from models import User
from werkzeug.security import generate_password_hash

# Used ChatGPT to help write this function: https://chat.openai.com
with app.app_context():
    username = 'admin'
    password = 'admin123'

    # Find existing user by username and delete if exists
    existing_user = User.query.filter_by(username=username).first()
    if existing_user:
        db.session.delete(existing_user)
        db.session.commit()
        print(f'Existing user "{username}" deleted.')

    # Create new admin user
    admin_user = User(
        username=username,
        password=generate_password_hash(password),
        is_admin=True
    )
    db.session.add(admin_user)
    db.session.commit()
    print(f'Admin user "{username}" created with password "{password}".')
