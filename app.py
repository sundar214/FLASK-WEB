from flask import Flask, render_template, request, redirect, url_for, flash
import pymysql
import os

app = Flask(__name__)
app.secret_key = '123db'  # Needed for flash messages

# Database connection function
def get_connection():
    return pymysql.connect(
        host='localhost',
        user='root',
        password='root',
        db='itech_db',
        cursorclass=pymysql.cursors.DictCursor
    )

# ------------------ ROUTES ------------------

# Home Page
@app.route('/')
def index():
    return render_template('index.html')

# About Us
@app.route('/aboutus')
def aboutus():
    return render_template('aboutus.html')

# Training
@app.route('/training')
def training():
    return render_template('training.html')

# Certification
@app.route('/certification')
def certification():
    return render_template('certification.html')

# Alliances
@app.route('/alliances')
def alliances():
    return render_template('alliances.html')

# Career
@app.route('/career')
def career():
    return render_template('career.html')

# Contact Us - Form submission
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        message = request.form.get('message')

        if not name or not email or not phone or not message:
            flash('All fields are required!', 'error')
            return redirect(url_for('contact'))

        try:
            con = get_connection()
            with con.cursor() as cur:
                cur.execute(
                    "INSERT INTO contacts (name, email, phone, message) VALUES (%s, %s, %s, %s)",
                    (name, email, phone, message)
                )
            con.commit()
            flash('Message sent successfully!', 'success')
        except Exception as e:
            flash(f'Error: {str(e)}', 'error')
        finally:
            con.close()

        return redirect(url_for('contact'))

    return render_template('contactus.html')


# ------------------ RUN APP ------------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))

