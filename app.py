from flask import Flask, render_template, request, redirect
import os
import psycopg2

load_dotenv()

app = Flask(__name__)

def get_db():
    return psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        sslmode="require"
    )


#def init_db():
#	conn=sqlite3.connect("data.db")
#	cur=conn.cursor()
#	cur.execute("""
#		create table if not exists
#		tabel_kontrol(
#			id INTEGER PRIMARY KEY AUTOINCREMENT,
#			tanggal TEXT NOT NULL,
#			kelas TEXT NOT NULL,
#			keterangan TEXT
#		)""")
#	conn.commit()
#	conn.close()

#init_db()

@app.route("/")
def home():
	return render_template("form.html")

@app.route("/simpan",methods=["POST"])
def simpan():
	tanggal = request.form["tanggal"]
	kelas = request.form["kelas"]
	keterangan = request.form["keterangan"]

#	conn=sqlite3.connect("data.db")
	conn=get_db()
	cur=conn.cursor()
	cur.execute(
		"insert into tabel_kontrol(tanggal,kelas,keterangan) values(%s,%s,%s)",
		(tanggal,kelas,keterangan)
	)

	conn.commit()
	conn.close()

	return redirect("/daftar")

@app.route("/daftar")
def daftar():
#	conn=sqlite3.connect("data.db")
	conn=get_db()
	cur=conn.cursor()

	cur.execute("select * from tabel_kontrol")
	data=cur.fetchall()

	conn.close()

	return render_template("daftar.html",data=data)

@app.route("/edit/<int:id>")
def edit(id):
#	conn=sqlite3.connect("data.db")
	conn=get_db()
	cur=conn.cursor()
	cur.execute(
		"SELECT * FROM tabel_kontrol WHERE id=%s",
		(id,)
	)

	data=cur.fetchone()

	return render_template(
		"edit.html",
		data=data
	)

@app.route("/update/<int:id>",methods=["POST"])
def update(id):
	tanggal=request.form["tanggal"]
	kelas=request.form["kelas"]
	keterangan=request.form["keterangan"]

#	conn=sqlite3.connect("data.db")
	conn=get_db()
	cur=conn.cursor()

	cur.execute("""
			UPDATE tabel_kontrol
			SET tanggal=%s,
				kelas=%s,
				keterangan=%s
			WHERE id=%s
	""", (
			tanggal,
			kelas,
			keterangan,
			id
	))

	conn.commit()
	conn.close()

	return redirect("/daftar")

@app.route("/delete/<int:id>")
def delete(id):
#	conn=sqlite3.connect("data.db")
	conn=get_db()
	cur=conn.cursor()
	cur.execute(
		"DELETE FROM tabel_kontrol WHERE id=%s",
		(id,)
	)

	conn.commit()
	conn.close()

	return redirect("/daftar")


if __name__=="__main__":
	app.run(debug=True)

