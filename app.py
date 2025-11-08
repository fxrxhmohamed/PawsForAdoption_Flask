from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, User, Pet

# main Flask app
app = Flask(__name__)
# SECRET_KEY is a special Flask configuration value that keeps your app secure to protect session cookies, Flask-Login, CSRF attacks
app.config['SECRET_KEY'] = 'paws_for_adoption_secret_1234'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///pets.db'
db.init_app(app)

# create an instance of the LoginManager
login_manager = LoginManager()
login_manager.init_app(app)


# tell flask how to find a user from the databse
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# this ensures the db table user and pet exists before any request
@app.before_request
def create_tables():
    db.create_all()

# this is the homepage where i retrieve all pets from the db
@app.route('/')
def index():
    pets = Pet.query.all()
    return render_template('index.html', pets=pets)

# this displays the registration form and saves the username and a hashed password to the db
@app.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = generate_password_hash(request.form['password'])
        new_user = User(username=username, password=password)
        db.session.add(new_user)
        db.session.commit()
        flash('Registered successfully!')
        return redirect(url_for('login'))
    return render_template('register.html')

# log the user in if valid username and password
@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        user = User.query.filter_by(username=request.form['username']).first()
        if user and check_password_hash(user.password, request.form['password']):
            login_user(user)
            return redirect(url_for('index'))
        flash('Invalid credentials')
    return render_template('login.html')

# log out the user and only logged in users can use it this is done using the decorator @login_required
@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

# pet detail page
@app.route('/pet/<int:pet_id>')
def pet_detail(pet_id):
    pet = Pet.query.get_or_404(pet_id)
    return render_template('pet_detail.html', pet=pet)

# marks the pet as adopted in the db, also only logged in users can use it
@app.route('/adopt/<int:pet_id>')
@login_required
def adopt(pet_id):
    pet = Pet.query.get_or_404(pet_id)
    pet.adopted = True
    db.session.commit()
    flash('You adopted this pet!')
    return redirect(url_for('index'))

# Used ChatGPT to help write this function: https://chat.openai.com
# Admin Dashboard to let them add new pets using a form
@app.route('/dashboard', methods=['GET', 'POST'])
@login_required
def dashboard():
    if not getattr(current_user, 'is_admin', False):  # safer check
        flash('Admins only!')
        return redirect(url_for('index'))

    if request.method == 'POST':
        # Get form data with defaults
        name = request.form.get('name', '').strip()
        species = request.form.get('species', '').strip()
        age = request.form.get('age', '').strip()
        description = request.form.get('description', '').strip()
        image_url = request.form.get('image_url', '').strip()

        # Validate required fields
        if not name or not species or not age:
            flash('Please fill in the required fields: Name, Species, and Age.')
            return redirect(url_for('dashboard'))

        try:
            age = int(age)
            if age < 0:
                raise ValueError("Age cannot be negative.")
        except ValueError:
            flash('Please enter a valid non-negative integer for age.')
            return redirect(url_for('dashboard'))

        new_pet = Pet(
            name=name,
            species=species,
            age=age,
            description=description,
            image_url=image_url if image_url else None
        )
        db.session.add(new_pet)
        db.session.commit()
        flash('Pet added successfully!')
        return redirect(url_for('dashboard'))  # avoid form resubmission

    pets = Pet.query.all()
    return render_template('dashboard.html', pets=pets)

# Used ChatGPT to help write this function: https://chat.openai.com
# delete button for pets, only for admin users
@app.route('/delete_pet/<int:pet_id>', methods=['POST'])
@login_required
def delete_pet(pet_id):
    if not getattr(current_user, 'is_admin', False):
        flash('Admins only!')
        return redirect(url_for('index'))

    pet = Pet.query.get_or_404(pet_id)
    db.session.delete(pet)
    db.session.commit()
    flash(f'Pet "{pet.name}" deleted successfully!')
    return redirect(url_for('dashboard'))


# run the app
if __name__ == '__main__':
    app.run(debug=True)

