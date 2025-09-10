from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)
app.config['SQLITE_DB'] = 'E:/UMY/ANTARA25/Multi/REMED/perpus.db'

def connect_db():
    conn = sqlite3.connect(app.config['SQLITE_DB'])
    conn.row_factory = sqlite3.Row
    return conn


with connect_db() as conn:
    conn.execute('''CREATE TABLE IF NOT EXISTS peminjaman(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        produk VARCHAR(100) NOT NULL,
        harga VARCHAR(100) NOT NULL,
        stok VARCHAR(100) NOT NULL,
        deskripsi VARCHAR(100) NOT NULL
    )''')
    conn.commit()
    
@app.route('/')
def index():
    conn = connect_db()
    perpus = conn.execute("SELECT * FROM peminjaman").fetchall()
    conn.close
    return render_template('index.html', perpus=perpus)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        prdouk = request.form['produk']
        harga = request.form['harga']
        stok = request.form['stok']
        deskripsi = request.form['deskripsi']
        conn = connect_db()
        conn.execute("INSERT INTO peminjaman(produk, harga, stok, deskripsi) VALUES (?, ?, ?, ?)", (prdouk, harga, stok, deskripsi))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    conn = connect_db()
    book = conn.execute("SELECT * FROM peminjaman WHERE id = ?", (id,)).fetchone()
    if not book:
        return "Peminjaman tidak ditemukan", 404
    
    if request.method == 'POST':
        produk = request.form['produk']
        harga = request.form['harga']
        stok = request.form['stok']
        deskripsi = request.form['deskripsi']
        conn.execute("UPDATE peminjaman SET produk = ?, harga = ?, stok = ?, deskripsi = ? WHERE id = ?", (produk, harga, stok, deskripsi, id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    
    conn.close()
    return render_template('edit.html', book=book)

@app.route('/delete/<int:id>')
def delete(id):
    conn = connect_db()
    conn.execute("DELETE FROM peminjaman WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)