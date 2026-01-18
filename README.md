<<<<<<< HEAD
# Login Authentication System

A simple yet secure user authentication system built with Flask, SQLite, and HTML/CSS.

## Features

- **User Registration**: Create new accounts with email and password validation
- **User Login**: Secure login with password hashing (Werkzeug security)
- **Session Management**: Persistent user sessions
- **Secured Dashboard**: Protected page accessible only to authenticated users
- **Password Security**: Bcrypt-style password hashing
- **Input Validation**: Server-side and client-side validation

## Project Structure

```
pro1/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── users.db              # SQLite database (auto-created)
├── templates/
│   ├── login.html        # Login page
│   ├── register.html     # Registration page
│   ├── dashboard.html    # Secured dashboard
│   └── success.html      # Registration success page
└── static/
    └── style.css         # Styling
```

## Installation & Setup

### Prerequisites
- Python 3.6 or higher
- pip (Python package manager)

### Steps

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Application**
   ```bash
   python app.py
   ```

3. **Access the Application**
   Open your browser and go to:
   ```
   http://localhost:5000
   ```

## Usage

### Register a New User
1. Click "Register here" link on the login page
2. Enter username, email, and password (minimum 6 characters)
3. Confirm your password
4. Click "Register"
5. You'll be redirected to login page upon successful registration

### Login
1. Enter your username and password
2. Click "Login"
3. You'll be redirected to the secured dashboard

### Secured Dashboard
- Only accessible after successful login
- Displays welcome message with your username
- Shows implemented features
- Click "Logout" to exit

## Security Features

1. **Password Hashing**: Passwords are hashed using Werkzeug's security functions
2. **SQL Injection Protection**: Uses parameterized queries
3. **Session Security**: Server-side session management
4. **Input Validation**: Both client and server-side validation
5. **HTTPS Ready**: Can be deployed with SSL/TLS

## Test Credentials

You can create your own account, or test with:
- Username: `testuser`
- Email: `test@example.com`
- Password: `password123`

## Database

- **Type**: SQLite
- **Location**: `users.db` (auto-created on first run)
- **Table**: `users` with columns:
  - `id`: Primary key
  - `username`: Unique username
  - `email`: Unique email
  - `password`: Hashed password

## Future Enhancements

- Email verification
- Password reset functionality
- Social login integration
- Two-factor authentication
- User profile management
- Remember me functionality
- Rate limiting for login attempts

## Deployment Notes

Before deploying to production:
1. Change the `secret_key` in `app.py` to a secure random string
2. Set `debug=False` in `app.py`
3. Use a proper WSGI server (Gunicorn, uWSGI)
4. Configure HTTPS/SSL
5. Use environment variables for sensitive data
6. Consider using a more robust database (PostgreSQL, MySQL)

## License

This project is open source and available for educational purposes.

## Support

For issues or questions, please refer to the Flask documentation:
- Flask: https://flask.palletsprojects.com/
- Werkzeug: https://werkzeug.palletsprojects.com/
=======
# OIBSIP1
>>>>>>> 7a8d121f2105681937e48c01e4f75a8d3a286532
