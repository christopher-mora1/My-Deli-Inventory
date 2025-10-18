from flask import Flask, render_template, request, redirect
import sqlite3
import os

DATABASE = 'inventory.db'ff

def init_db():
    if not os.path.exists(DATABASE):
        conn = sqlite3.connect(DATABASE)
        c = conn.cursor()
        c.execute('''
            CREATE TABLE items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                quantity INTEGER NOT NULL,
                unit TEXT,
                expiration TEXT,
                category TEXT,
                cost REAL
            )
        ''')
        conn.commit()
        conn.close()

app = Flask(__name__)

@app.route('/')
def home():
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute('SELECT name, quantity, unit, expiration, category, cost FROM items')
    items = c.fetchall()
    conn.close()


    return render_template('index.html', items=items)

@app.route('/add', methods=['POST'])
def add_item():
    name = request.form['name']
    quantity = int(request.form['quantity'])
    unit = request.form.get('unit')
    expiration = request.form.get('expiration')
    category = request.form.get('category')
    cost = request.form.get('cost')

    cost = float(cost) if cost else None

    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute('''
    INSERT INTO items (name, quantity, unit, expiration, category, cost)
    VALUES(?,?,?,?,?,?)
    ''', (name,quantity, unit, expiration,category,cost))
    conn.commit()
    conn.close()

    return redirect('/')
if __name__ == '__main__':
    init_db()
    app.run(debug=True)