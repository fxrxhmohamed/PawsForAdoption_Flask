# Paws for Adoption

#### Video Demo: https://youtu.be/RLthwh6dE2I

## Project Overview

"Paws for Adoption" is a full-stack web application designed to facilitate the process of finding and adopting pets. Built using Python's Flask framework along with SQLAlchemy and Flask-Login, this project provides an accessible platform where users can register, browse available pets, and adopt animals seeking a home. It includes an admin dashboard to manage pet listings, ensuring that only authorized users can add or remove pets.

This project aims to address the challenge many animal shelters face: effectively connecting potential adopters with pets in need. By creating a user-friendly and secure platform, it encourages responsible adoption and helps shelters maintain an organized database of animals. The application emphasizes simplicity and security, balancing functionality with ease of use.

---

## Features and Functionality

### User Features:
- **Registration and Login:** New users can create accounts securely with hashed passwords. Returning users can log in and maintain authenticated sessions.
- **Browse Pets:** Users can view all available pets on the homepage, including detailed pages for each pet displaying age, species, description, and adoption status.
- **Adopt Pets:** Logged-in users can adopt pets through the pet detail page. Once adopted, pets are marked accordingly, preventing duplicate adoptions.
- **Logout:** Users can securely log out to protect their account sessions.

### Admin Features:
- **Admin Dashboard:** Accessible only by admin users, this dashboard allows the addition of new pets with relevant details such as name, species, age, description, and optional image URL.
- **Pet Management:** Admins can view all pets and their adoption status, with controls to manage the listings effectively.
- **Data Integrity:** The application ensures required fields are filled and validates data such as age to avoid incorrect entries.
- **Security:** Admin access is protected by an `is_admin` boolean flag in the User model, and non-admin users attempting to access admin routes are redirected.

### User Experience:
- The UI is built using Bootstrap for a clean, responsive design compatible across devices.
- Flash messages provide immediate feedback to users on their actions, such as successful registration, login failures, and adoption confirmation.
- Pet images enhance visual appeal; default images appear if no URL is provided.

---

## Project Structure and File Roles

- **app.py**
  This is the heart of the application. It sets up the Flask app, database connections, user login management, and routes for all pages including the homepage, registration, login, pet details, adoption, and the admin dashboard. It handles form submissions, user authentication, and data validation.

- **models.py**
  Contains the SQLAlchemy models defining the database schema. The `User` model includes fields for username, hashed password, and an admin flag, while the `Pet` model includes pet-specific data such as name, species, age, description, image URL, and adoption status.

- **templates/**
  This directory holds all Jinja2 HTML templates used to render dynamic content. The base template provides a consistent layout with a navbar and footer, and child templates extend it to provide page-specific content like pet listings and forms.

- **instance/pets.db**
  The SQLite database file stores all user and pet data persistently. Using SQLite simplifies deployment while providing a reliable backend.

- **create_admin.py**
  A utility script to create an initial admin user in the database. This script prevents duplicate admin creation by checking if the admin user already exists.


---

## Design and Implementation Choices

### Frameworks and Libraries
I chose **Flask** for its lightweight and flexible nature, which is ideal for rapid development of web applications. Its simplicity aligns with the scope of this project while still allowing robust features such as session management and templating.

For the database, **SQLAlchemy** was selected as it provides an intuitive ORM interface that abstracts SQL queries into Python classes and methods, enhancing maintainability and reducing boilerplate code.

User authentication is implemented using **Flask-Login** and password hashing with Werkzeug’s security utilities. This ensures user credentials are handled securely, following best practices.

### Database Design
The database schema is straightforward yet effective. The `User` model tracks registered users and distinguishes admins through a boolean flag. The `Pet` model captures all necessary information about each animal, including adoption status to avoid duplication or inconsistent state.

### Security Considerations
- Passwords are never stored in plain text; instead, they are hashed using a strong, salted hashing function.
- Admin routes are protected by decorators and explicit checks to prevent unauthorized access.
- Flash messages provide non-intrusive but clear feedback to users, improving usability and reducing confusion.

### User Experience
The interface uses **Bootstrap 5**, enabling responsive design without complex custom CSS. Navigation is streamlined with clear options based on login status, and forms are validated both client- and server-side.

### Challenges and Solutions
One challenge was implementing role-based access control cleanly; this was addressed by adding an `is_admin` field and checking this flag on admin-only routes.

Ensuring smooth adoption flow required careful update of pet statuses and consistent UI feedback, achieved through database transactions and flash messages.

---

## Future Work and Improvements

While the application meets the initial goals, there are several areas for expansion:

- **User Profiles:** Allow users to view and manage their adoption history.
- **Pet Search and Filtering:** Add functionality to search pets by species, age, or availability.
- **Image Uploads:** Integrate image upload support instead of relying on URLs.
- **Email Notifications:** Send confirmation emails upon successful registration or adoption.
- **Accessibility Improvements:** Enhance usability for users with disabilities.

---

## AI Assistance Disclosure

This project was developed primarily by me, with the assistance of AI tools such as ChatGPT. AI was used as a helper for debugging, code generation suggestions, and best practices. All code was reviewed and adapted personally to ensure understanding and correctness. Relevant citations are included in comments where applicable.

---

## Conclusion

"Paws for Adoption" represents a meaningful application that brings together concepts learned throughout CS50’s Introduction to Computer Science. It is a complete web application with user authentication, role management, database interactions, and a polished frontend. I hope it can serve as a foundation for more advanced projects and contribute positively by supporting pet adoption awareness.

Thank you for considering my submission.

---

*Last updated: 8 November 2025*

