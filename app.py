from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

catatan = []

@app.route('/')
def index():
    return render_template('index.html', catatan=catatan)

@app.route('/tambah', methods=['GET', 'POST'])
def tambah():
    if request.method == 'POST':
        isi = request.form['isi']
        catatan.append(isi)
        return redirect(url_for('index'))
    return render_template('tambah.html')

@app.route('/hapus/<int:id>')
def hapus(id):
    if 0 <= id < len(catatan):
        catatan.pop(id)
    return redirect(url_for('index'))

# BAGIAN INI PENTING! ⬇
if __name__ == '__main__':
    app.run(debug=True)