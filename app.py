from flask import Flask, render_template, request, redirect, url_for
import pyodbc

app = Flask(__name__)

# SQL Server connection
conn = pyodbc.connect(
    'DRIVER={ODBC Driver 17 for SQL Server};'
    'SERVER=DESKTOP-ANFOV2L\\SQLEXPRESS;'
    'DATABASE=BOCBank;'
    'Trusted_Connection=yes;'
)
cursor = conn.cursor()


# Home Page
@app.route('/')
def index():
    cursor.execute("SELECT * FROM Customers")
    customers = cursor.fetchall()
    return render_template('index.html', customers=customers)


# Add Customer
@app.route('/add', methods=['GET', 'POST'])
def add_customer():
    if request.method == 'POST':
        try:
            customer_id = request.form['customer_id']
            first_name = request.form['first_name']
            last_name = request.form['last_name']
            city = request.form['city']
            phone = request.form['phone']

            cursor.execute("""
                INSERT INTO Customers (CustomerID, FirstName, LastName, City, PhoneNumber)
                VALUES (?, ?, ?, ?, ?)
            """, (customer_id, first_name, last_name, city, phone))

            conn.commit()

            return redirect(url_for('index'))

        except Exception as e:
            return f"Error: {e}"

    return render_template('add_customer.html')


if __name__ == '__main__':
    app.run(debug=True)