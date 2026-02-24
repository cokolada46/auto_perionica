from flask import Flask, render_template, request, redirect, session, url_for, Response
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename

import mysql.connector
import mariadb
import random
import ast
import os
import uuid

app = Flask(__name__)



kor = [
        #{"id": 12353, "ime": "Marko", "prezime": "Marković", "email": "marko.markovic@example.com", "rola": "Administrator"},
        #{"id": 22453, "ime": "Ana", "prezime": "Ančić", "email": "ana.ancic@example.com", "rola": "Profesor"},
        #{"id": 36331, "ime": "Jovan", "prezime": "Jovanović", "email": "jovan.jovanovic@example.com", "rola": "Student"},
        #{"id": 45663, "ime": "Mila", "prezime": "Milić", "email": "mila.milic@example.com", "rola": "Administrator"},
        #{"id": 56421, "ime": "Ivan", "prezime": "Ivić", "email": "ivan.ivic@example.com", "rola": "Student"},
    ]

app.secret_key = os.urandom(24) 

korisnici_sort_mode = 0

UPLOAD_FOLDER = "static/uploads/" 
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER 
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024

# za myphpadmin
#konekcija = mysql.connector.connect(
#    host="127.0.0.1",
#    password = "",
#    user = "root",
#    database = "auto_perionica",
#   port=3308,
#   auth_plugin = "mysql_native_password"
#)

#default
konekcija = mysql.connector.connect(
    
   password = "root",
   user = "root",
   database = "auto_perionica",
  port=3306,
  auth_plugin = "mysql_native_password"
)

try:
    kursor = konekcija.cursor(dictionary=True, buffered=True)
except Exception as e:
    print("Kursor nedostupan:", e)
    kursor = None


def ulogovan():
    if "ulogovani_korisnik" in session:
        return True
    else:
        return False
    
def rola():
    if ulogovan():
        return ast.literal_eval(session["ulogovani_korisnik"]).pop("rola")
    
@app.route('/login', methods=['GET', 'POST'])
def login(): 
    if request.method == 'GET': 
        return render_template('login.html') 
    if request.method == 'POST':
        forma = request.form
        upit = "SELECT * FROM korisnici WHERE email = %s"
        vrednost = (forma['email'],)
        kursor.execute(upit, vrednost)
        korisnik = kursor.fetchone()

        if korisnik["rola"] == 'Klijent':
            if korisnik["lozinka"] == forma['lozinka']:
                session["ulogovani_korisnik"] = str(korisnik)
    
                session["ulogovani_korisnik_id"] = korisnik["id"]
                return redirect(url_for('klijent_self'))
            
            elif check_password_hash(korisnik["lozinka"], forma['lozinka']):
                session["ulogovani_korisnik"] = str(korisnik)
                
                session["ulogovani_korisnik_id"] = korisnik["id"]
                return redirect(url_for('klijent_self'))
            
            return render_template("login.html")
        
        elif korisnik != None:
            
            if korisnik["lozinka"] == forma['lozinka']:
                session["ulogovani_korisnik"] = str(korisnik)
                
                session["ulogovani_korisnik_id"] = korisnik["id"]
                return redirect(url_for("render_korisnici"))
            
            elif check_password_hash(korisnik["lozinka"], forma['lozinka']):
                session["ulogovani_korisnik"] = str(korisnik)
                
                session["ulogovani_korisnik_id"] = korisnik["id"]
                return redirect(url_for("render_korisnici"))
            
            return render_template("login.html")
        else:
            return render_template("login.html")
        
@app.route('/logout')
def logout(): 
    session.pop("ulogovani_korisnik", None)
    return redirect(url_for("render_login"))
    

@app.route('/', methods = ['GET'])
def render_login():
    return redirect(url_for('login'))

@app.route('/korisnici', methods=['GET', 'POST'])
def render_korisnici():
    
    global korisnici_sort_mode

    if ulogovan():
        
        if request.method == 'POST':
            checks = request.form.getlist('check')
            if 'Rola-pretraga' in checks:
                korisnici_sort_mode = 1
            else:
                
                korisnici_sort_mode = 0

        
        try:
            upit = "SELECT * FROM korisnici"
            kursor.execute(upit)
            korisnici = kursor.fetchall() or []

        except Exception as e:
            print('Greska uvozenja "korisnici" iz baze podataka:', e)
            korisnici = []

        
        if korisnici_sort_mode == 0:
            
            try:
                korisnici.sort(key=lambda u: int(u['id']) if u.get('id') is not None else float('inf'))
            except Exception:
                pass
            try:
                kor.sort(key=lambda u: int(u['id']))
            except Exception:
                pass
        else:
            
            role_order = {'Administrator': 0, 'Radnik': 1, 'Klijent': 2}
            korisnici.sort(key=lambda u: (role_order.get(u.get('rola'), 99), int(u['id']) if u.get('id') is not None else float('inf')))
            kor.sort(key=lambda u: (role_order.get(u.get('rola'), 99), int(u['id'])))

        
        strana = request.args.get('page', '1')
        try:
            strana = max(1, int(strana))
        except ValueError:
            strana = 1
        per_page = 5
        total = len(korisnici)
        total_strana = (total + per_page - 1) // per_page if total else 1
        start = (strana - 1) * per_page
        korisnici = korisnici[start : start + per_page]

        
        prethodna_strana = url_for('render_korisnici', page=strana - 1) if strana > 1 else '#'
        sledeca_strana = url_for('render_korisnici', page=strana + 1) if strana < total_strana else '#'

        
        current_rola = rola() if ulogovan() else None
        return render_template(
            'korisnici.html',
            korisnici=korisnici,
            kor=kor,
            rola=current_rola,
            sort_mode=korisnici_sort_mode,
            strana=strana,
            prethodna_strana=prethodna_strana,
            sledeca_strana=sledeca_strana,
            total_strana=total_strana,
        )

@app.route('/korisnik_novi', methods = ['GET', 'POST'])
def render_korisnik_novi():
    if ulogovan():
        
       
        if request.method == 'GET': 
            return render_template('korisnik_novi.html')


        
        if request.method == 'POST':
            forma = request.form
            dodaj_u = forma.get('DB-or-memory')

            if dodaj_u == 'db':
                hesovana_lozinka = generate_password_hash(forma['lozinka'])
                vrednosti = (
                forma['ime'],
                forma['prezime'],
                forma['email'],
                forma['rola'],
                hesovana_lozinka
                )

                upit = """
                INSERT INTO korisnici 
                (ime, prezime, email, rola, lozinka) 
                VALUES (%s, %s, %s, %s, %s)
                """
                kursor.execute(upit, vrednosti)
                konekcija.commit()

            elif dodaj_u == 'memory':

                num = random.randint(10000, 99999)

                vrednosti = {
                    "id": num,
                    "ime" : forma['ime'],
                    "prezime" : forma['prezime'],
                    "email" : forma['email'],
                    "rola" : forma['rola'],
                    "lozinka" : forma['lozinka'],
                }
        
                kor.append(vrednosti)
        
            else:
                return "Nevalidan izbor za dodavanje korisnika", 400
       
            next_url = request.form.get('next') or request.args.get('next') or url_for('render_korisnici')
          
            if not str(next_url).startswith('/'):
                next_url = url_for('render_korisnici')
            return redirect(next_url)
    
@app.route('/korisnik_izmena/<id>', methods=["GET", "POST"])
def korisnik_izmena(id) :
        
    if ulogovan():
        if request.method == 'GET':

            if int(id) < 10000:
                upit = "SELECT * FROM korisnici WHERE id = %s"
                vrednost = (id,)
                kursor.execute(upit, vrednost)
                korisnik = kursor.fetchone()
            
            
            if int(id) >= 10000:
                korisnik = next((k for k in kor if k['id'] == int(id)), None)

                if not korisnik:
                    return "Korisnik nije pronađen" + str(id), 404

            return render_template('korisnik_izmena.html', korisnik=korisnik)
    
    

        if request.method == 'POST':
            if int(id) < 10000:
                upit = """
                UPDATE korisnici
                SET ime = %s, prezime = %s, email = %s, rola = %s, lozinka = %s 
                WHERE id = %s
                """
                forma = request.form
                hesovana_lozinka = generate_password_hash(forma['lozinka'])
                vrednosti = (  
                    forma['ime'],
                    forma['prezime'],
                    forma['email'],
                    forma['rola'],
                    hesovana_lozinka,
                    id
                )
                kursor.execute(upit, vrednosti)
                konekcija.commit()

               
                kursor.execute("SELECT * FROM korisnici WHERE id = %s", (id,))
                korisnik= kursor.fetchone()
        
            elif int(id) >= 10000:
                
                korisnik = next((k for k in kor if k['id'] == int(id)), None)
                if not korisnik:
                    return "Korisnik nije pronađen" + str(id), 404
                
                korisnik['ime'] = request.form['ime']
                korisnik['prezime'] = request.form['prezime']
                korisnik['email'] = request.form['email']
                korisnik['rola'] = request.form['rola']
                
       
            if korisnik['rola'] == 'Radnik':
                upit = "UPDATE radnici SET ime = %s, prezime = %s, email = %s WHERE id = %s"
                vrednosti = (korisnik['ime'], korisnik['prezime'], korisnik['email'], korisnik['id'])
                kursor.execute(upit, vrednosti)
                konekcija.commit()

            if korisnik['rola'] == 'Klijent':
                upit = "UPDATE klijenti SET ime = %s, prezime = %s, email = %s WHERE id = %s"
                vrednosti = (korisnik['ime'], korisnik['prezime'], korisnik['email'], korisnik['id'])
                kursor.execute(upit, vrednosti)
                konekcija.commit()
            

            return redirect(url_for('render_korisnici'))

    
    
@app.route('/korisnik_brisanje/<id>', methods=["POST"]) 
def korisnik_brisanje(id):
    if ulogovan():
        if int(id) < 10000:
            upit = "DELETE FROM korisnici WHERE id = %s"
            vrednost = (id,)
            kursor.execute(upit, vrednost)
            konekcija.commit()
            return redirect(url_for('render_korisnici'))
        
        elif int(id) >= 10000:
            global kor
            kor = [k for k in kor if k["id"] != int(id)]
            return redirect(url_for('render_korisnici'))

    

    

@app.route('/database_memorija/<int:id>', methods=["GET"])
def database_memorija(id):

    if ulogovan():
        global kor
        
        korisnik = next((k for k in kor if k['id'] == int(id)), None)
        if not korisnik:
            print(f"database_memorija: korisnik u memoriji sa id'jem={id} nije pronadjen")
            return redirect(url_for('render_korisnici'))

    
        try:
            kursor.execute("SELECT id FROM korisnici")
            rows = kursor.fetchall() or []
            used_ids = {int(r['id']) for r in rows if r.get('id') is not None}
        except Exception as e:
            print("Greska uvozenja id'ja iz baze podataka u database_memorija:", e)
            return redirect(url_for('render_korisnici'))

       
        new_id = 1
        while new_id in used_ids:
            new_id += 1

       
        try:
            hesovana_lozinka = generate_password_hash(korisnik.get('lozinka', ''))
            upit = "INSERT INTO korisnici (id, ime, prezime, email, rola, lozinka) VALUES (%s, %s, %s, %s, %s, %s)"
            vrednosti = (new_id, korisnik['ime'], korisnik['prezime'], korisnik['email'], korisnik['rola'], hesovana_lozinka)
            kursor.execute(upit, vrednosti)
            konekcija.commit()
        except Exception as e:
            print("Greska unosenja datog id'ja u bazu podataka:", e)

    
        kor = [k for k in kor if k['id'] != int(id)]

        return redirect(url_for('render_korisnici'))
    
@app.route('/radnici', methods=['GET'])
def render_radnici():
    if ulogovan():
        try:
            upit = "SELECT * FROM korisnici"
            kursor.execute(upit)
            korisnici = kursor.fetchall() or []

            upit_radnici = "SELECT * FROM radnici"
            kursor.execute(upit_radnici)
            radnici = kursor.fetchall() or []
        

        except Exception as e:
            print('Greska uvozenja "korisnici" iz baze podataka:', e)
            korisnici = []
            radnici = []


        radnici_ids = {r['id'] for r in radnici}  

        radnik_korisnici = [k for k in korisnici if k.get('rola') == 'Radnik']

        args = request.args.to_dict()
        order_by_k = args.get('order_by_k', 'id').lower()
        order_type_k = args.get('order_type_k', 'asc').lower()
        if 'order_by_k' in args:
            if args.get('prethodni_order_by_k') == args.get('order_by_k'):
                order_type_k = 'desc' if order_type_k == 'asc' else 'asc'
            else:
                order_type_k = 'asc'
        order_by_r = args.get('order_by_r', 'id').lower()
        order_type_r = args.get('order_type_r', 'asc').lower()
        if 'order_by_r' in args:
            if args.get('prethodni_order_by_r') == args.get('order_by_r'):
                order_type_r = 'desc' if order_type_r == 'asc' else 'asc'
            else:
                order_type_r = 'asc'

        allowed_k = ('id', 'ime', 'prezime', 'email') 
        allowed_r = ('id', 'ime', 'prezime', 'email')
        if order_by_k not in allowed_k:
            order_by_k = 'id'
        if order_by_r not in allowed_r:
            order_by_r = 'id'

        def sort_key_k(u):
            val = u.get(order_by_k)
            if val is None:
                return ''
            if order_by_k == 'id':
                try:
                    return (0, int(val))
                except (TypeError, ValueError):
                    return (1, str(val))
            return (1, str(val).lower())

        def sort_key_r(u):
            val = u.get(order_by_r)
            if val is None:
                return ''
            if order_by_r == 'id':
                try:
                    return (0, int(val))
                except (TypeError, ValueError):
                    return (1, str(val))
            return (1, str(val).lower())

        radnik_korisnici.sort(key=sort_key_k, reverse=(order_type_k == 'desc'))
        radnici.sort(key=sort_key_r, reverse=(order_type_r == 'desc'))

        
        strana = request.args.get('page', '1')
        try:
            strana = max(1, int(strana))
        except ValueError:
            strana = 1
        per_page = 5
        total_k = len(radnik_korisnici)
        total_r = len(radnici)
        total_strana = max(
            (total_k + per_page - 1) // per_page if total_k else 1,
            (total_r + per_page - 1) // per_page if total_r else 1,
        )
        start = (strana - 1) * per_page
        korisnici = radnik_korisnici[start : start + per_page]
        radnici = radnici[start : start + per_page]

        
        def radnici_url(page_num):
            if page_num < 1 or page_num > total_strana:
                return '#'
            return url_for('render_radnici', page=page_num, order_by_k=order_by_k, order_type_k=order_type_k,
                           order_by_r=order_by_r, order_type_r=order_type_r)

        prethodna_strana = radnici_url(strana - 1)
        sledeca_strana = radnici_url(strana + 1)

        current_rola = rola() if ulogovan() else None
        return render_template(
            'radnici.html',
            korisnici=korisnici,
            kor=kor,
            radnici=radnici,
            rola=current_rola,
            radnici_ids=radnici_ids,
            strana=strana,
            prethodna_strana=prethodna_strana,
            sledeca_strana=sledeca_strana,
            total_strana=total_strana,
            args=args,
            order_by_k=order_by_k,
            order_type_k=order_type_k,
            order_by_r=order_by_r,
            order_type_r=order_type_r,
        )

@app.route('/radnik_novi/<id>', methods=['GET', 'POST'])
def render_radnik_korisnik_novi(id):
    
    if ulogovan():
        if request.method == 'GET':
            upit = "SELECT * FROM korisnici WHERE id = %s"
            kursor.execute(upit, (id,))
            korisnik = kursor.fetchone()

            upit_klijenti = "SELECT * FROM klijenti"
            kursor.execute(upit_klijenti)
            klijenti = kursor.fetchall() or []
    
            return render_template('radnik_korisnik_novi.html', korisnik=korisnik, klijenti=klijenti)
        
        if request.method == 'POST':
            forma = request.form

            naziv_slike = ""
            if 'slika' in request.files:
                file = request.files['slika']
                if file and file.filename:
                    filename = secure_filename(file.filename)
                    unique_name = f"{uuid.uuid4().hex}_{filename}"
                    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
                    file.save(os.path.join(app.config['UPLOAD_FOLDER'], unique_name))
                    naziv_slike = unique_name

            try:
            
                vrednosti = (
                        id,
                        forma['ime'],
                        forma['prezime'],
                        forma['email'],
                        naziv_slike,
                        forma['datum_rodjenja'],
                        forma['telefon'],
                        forma['datum_zaposlenja'],
                        forma['pozicija'],
                        forma['radno_vreme'],
                        forma['plata'],
                        forma['grad'],
                        forma['status'],
                        forma['napomena']
                    )

                upit = """
                INSERT INTO radnici
                (id, ime, prezime, email, slika, datum_rodjenja, telefon, datum_zaposlenja, pozicija, radno_vreme, plata, grad, status, napomena) 
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """
                kursor.execute(upit, vrednosti)
            
                klijenti_iz_forme_lista = request.form.getlist("klijent_id[]")
            
                for klijent_id in klijenti_iz_forme_lista:
                    kursor.execute(
                    """
                    INSERT INTO radnik_klijent (radnik_id, klijent_id)
                    VALUES (%s, %s)
                    """,
                    (id, klijent_id)
                )
                    
                konekcija.commit()

            except Exception as e:
                konekcija.rollback()
                raise e


                
            return redirect(url_for('render_radnici'))
        
@app.route('/radnik_brisanje/<id>', methods=["POST"])
def radnik_brisanje(id):
    
    if ulogovan():
        
        if request.form.get('action') == 'obrisi_radnika_korisnika':
            
            try:
                kursor.execute("DELETE FROM radnici WHERE id = %s", (id,))
                kursor.execute("DELETE FROM korisnici WHERE id = %s", (id,))
                konekcija.commit()
            except Exception as e:
                print('Greska pri brisanju radnik+korisnik:', e)

        elif request.form.get('action') == 'obrisi_radnika':
            
            try:
                kursor.execute("DELETE FROM radnici WHERE id = %s", (id,))
                konekcija.commit()
            except Exception as e:
                print('Greska pri brisanju radnika:', e)

        
        next_page = request.form.get('next', 'radnici')
        if next_page == 'korisnici': 
            return redirect(url_for('render_korisnici'))
        return redirect(url_for('render_radnici'))

@app.route('/radnik_self', methods=['GET'])
def radnik_self():
    if ulogovan():

        ulogovani_id = session.get("ulogovani_korisnik_id")

        kursor_info = konekcija.cursor(dictionary=True, buffered=True)
        
        upit = "SELECT * FROM radnici WHERE id = %s"
        kursor_info.execute(upit, (ulogovani_id,))
        radnik = kursor_info.fetchone()

        if not radnik:
            return "Nemate kreiranog radnika", 404
        
        upit = """
        SELECT k.* 
        FROM klijenti k
        JOIN radnik_klijent rk ON rk.klijent_id = k.id
        WHERE rk.radnik_id = %s
        """
        kursor_info.execute(upit, (ulogovani_id,))
        klijenti_radnika = kursor_info.fetchall()
        
        kursor_info.close()
            

        return render_template("radnik_info.html", radnik=radnik, klijenti_radnika=klijenti_radnika)

@app.route('/radnik_info/<id>', methods=['GET'])
def render_radnik_info(id):
    if ulogovan():

        kursor_info = konekcija.cursor(dictionary=True, buffered=True)
        
        upit = "SELECT * FROM radnici WHERE id = %s"
        kursor_info.execute(upit, (id,))
        radnik = kursor_info.fetchone()

        upit = """
        SELECT k.* 
        FROM klijenti k
        JOIN radnik_klijent rk ON rk.klijent_id = k.id
        WHERE rk.radnik_id = %s
        """
        kursor_info.execute(upit, (id,))
        klijenti_radnika = kursor_info.fetchall()

        kursor_info.close()

        return render_template('radnik_info.html', radnik=radnik, klijenti_radnika=klijenti_radnika)
            
    
@app.route('/radnik_izmena/<id>', methods=['GET', 'POST'])
def render_radnik_izmena(id):
    if ulogovan():
        if request.method == 'GET':

            kursor_izmena = konekcija.cursor(dictionary=True, buffered=True)
        
            upit = "SELECT * FROM radnici WHERE id = %s"
            kursor_izmena.execute(upit, (id,))
            radnik = kursor_izmena.fetchone()

            upit = """
            SELECT k.* 
            FROM klijenti k
            JOIN radnik_klijent rk ON rk.klijent_id = k.id
            WHERE rk.radnik_id = %s
            """
            kursor_izmena.execute(upit, (id,))
            klijenti_radnika = kursor_izmena.fetchall()

            kursor_izmena.close()

            upit_klijenti = "SELECT * FROM klijenti"
            kursor.execute(upit_klijenti)
            klijenti = kursor.fetchall() or []


            return render_template('radnik_izmena.html', radnik=radnik, klijenti=klijenti, klijenti_radnika=klijenti_radnika)
        
        if request.method == 'POST':
            forma = request.form

            upit = """
            UPDATE radnici
            SET ime = %s, prezime = %s, email = %s, slika = %s, datum_rodjenja = %s,
            telefon = %s, datum_zaposlenja = %s, pozicija = %s, radno_vreme = %s,
            plata = %s, grad = %s, status = %s, napomena = %s
            WHERE id = %s
            """
            

            
            naziv_slike = forma.get('stara_slika', '') 
            file = request.files.get('slika')
            if file and file.filename:
                filename = secure_filename(file.filename)
                unique_name = f"{uuid.uuid4().hex}_{filename}"
                os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
                file.save(os.path.join(app.config['UPLOAD_FOLDER'], unique_name))
                naziv_slike = unique_name
            
            
            try:
            
                vrednosti = (
                
                    forma['ime'],
                    forma['prezime'],
                    forma['email'],
                    naziv_slike,
                    forma['datum_rodjenja'],
                    forma['telefon'],
                    forma['datum_zaposlenja'],
                    forma['pozicija'],
                    forma['radno_vreme'],
                    forma['plata'],
                    forma['grad'],
                    forma['status'],
                    forma['napomena'],
                    id
                )

                kursor.execute(upit, vrednosti)

                klijenti_iz_forme_lista = request.form.getlist("klijent_id[]")
            
                for klijent_id in klijenti_iz_forme_lista:
                    kursor.execute(
                    """
                    INSERT INTO radnik_klijent (radnik_id, klijent_id)
                    VALUES (%s, %s)
                    """,
                    (id, klijent_id)
                )
                    
                konekcija.commit()

            except Exception as e:
                konekcija.rollback()
                raise e
            

            return redirect(url_for('render_radnici'))
        


@app.route('/klijenti', methods=['GET'])
def render_klijenti():
    if ulogovan():
        try:
            upit = "SELECT * FROM korisnici"
            kursor.execute(upit)
            korisnici = kursor.fetchall() or []

            upit_klijenti = "SELECT * FROM klijenti"
            kursor.execute(upit_klijenti)
            klijenti = kursor.fetchall() or []
        

        except Exception as e:
            print('Greska uvozenja "korisnici" iz baze podataka:', e)
            korisnici = []
            klijenti = []


        klijenti_ids = {kl['id'] for kl in klijenti}  
        
        klijent_korisnici = [k for k in korisnici if k.get('rola') == 'Klijent']

        args = request.args.to_dict()
        order_by_k = args.get('order_by_k', 'id').lower()
        order_type_k = args.get('order_type_k', 'asc').lower()
        if 'order_by_k' in args:
            if args.get('prethodni_order_by_k') == args.get('order_by_k'):
                order_type_k = 'desc' if order_type_k == 'asc' else 'asc'
            else:
                order_type_k = 'asc'
        order_by_kl = args.get('order_by_kl', 'id').lower()
        order_type_kl = args.get('order_type_kl', 'asc').lower()
        if 'order_by_kl' in args:
            if args.get('prethodni_order_by_kl') == args.get('order_by_kl'):
                order_type_kl= 'desc' if order_type_kl == 'asc' else 'asc'
            else:
                order_type_kl = 'asc'

        allowed_k = ('id', 'ime', 'prezime', 'email') 
        allowed_kl = ('id', 'ime', 'prezime', 'email')
        if order_by_k not in allowed_k:
            order_by_k = 'id'
        if order_by_kl not in allowed_kl:
            order_by_kl = 'id'

        def sort_key_k(u):
            val = u.get(order_by_k)
            if val is None:
                return ''
            if order_by_k == 'id':
                try:
                    return (0, int(val))
                except (TypeError, ValueError):
                    return (1, str(val))
            return (1, str(val).lower())

        def sort_key_kl(u):
            val = u.get(order_by_kl)
            if val is None:
                return ''
            if order_by_kl == 'id':
                try:
                    return (0, int(val))
                except (TypeError, ValueError):
                    return (1, str(val))
            return (1, str(val).lower())

        klijent_korisnici.sort(key=sort_key_k, reverse=(order_type_k == 'desc'))
        klijenti.sort(key=sort_key_kl, reverse=(order_type_kl == 'desc'))


        strana = request.args.get('page', '1')
        try:
            strana = max(1, int(strana))
        except ValueError:
            strana = 1
        per_page = 5
        total_k = len(klijent_korisnici)
        total_kl = len(klijenti)
        total_strana = max(
            (total_k + per_page - 1) // per_page if total_k else 1,
            (total_kl + per_page - 1) // per_page if total_kl else 1,
        )
        start = (strana - 1) * per_page
        korisnici = klijent_korisnici[start : start + per_page]
        klijenti = klijenti[start : start + per_page]

        
        def klijenti_url(page_num):
            if page_num < 1 or page_num > total_strana:
                return '#'
            return url_for('render_klijenti', page=page_num, order_by_k=order_by_k, order_type_k=order_type_k,
                           order_by_kl=order_by_kl, order_type_kl=order_type_kl)

        prethodna_strana = klijenti_url(strana - 1)
        sledeca_strana = klijenti_url(strana + 1)

        
        current_rola = rola() if ulogovan() else None
        return render_template(
            'klijenti.html',
            korisnici=korisnici,
            kor=kor,
            klijenti=klijenti,
            rola=current_rola,
            klijenti_ids=klijenti_ids,
            strana=strana,
            prethodna_strana=prethodna_strana,
            sledeca_strana=sledeca_strana,
            total_strana=total_strana,
            args=args,
            order_by_k=order_by_k,
            order_type_k=order_type_k,
            order_by_kl=order_by_kl,
            order_type_kl=order_type_kl,
        )

@app.route('/klijent_novi/<id>', methods=['GET', 'POST'])
def render_klijent_korisnik_novi(id):
    
    if ulogovan():
        if request.method == 'GET':
            upit = "SELECT * FROM korisnici WHERE id = %s"
            kursor.execute(upit, (id,))
            korisnik = kursor.fetchone()
            
            upit_klijenti = "SELECT * FROM radnici"
            kursor.execute(upit_klijenti)
            radnici = kursor.fetchall() or []

            return render_template('klijent_korisnik_novi.html', korisnik=korisnik, radnici=radnici)

            
        
        if request.method == 'POST':
            forma = request.form
            

            naziv_slike = ""
            if 'slika' in request.files:
                file = request.files['slika']
                if file and file.filename:
                    filename = secure_filename(file.filename)
                    unique_name = f"{uuid.uuid4().hex}_{filename}"
                    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
                    file.save(os.path.join(app.config['UPLOAD_FOLDER'], unique_name))
                    naziv_slike = unique_name

            try:
                 
            
                vrednosti = (
                    id,
                    forma['ime'],
                    forma['prezime'],
                    forma['email'],
                    naziv_slike,
                    forma['datum_rodjenja'],
                    forma['telefon'],
                    forma['drzava'],
                    forma['adresa'],
                    forma['grad'],
                    forma['postanski_broj'],
                    forma['vozila'],
                    forma['registracija'],
                    forma['tip_vozila']
                )

                upit = """
                INSERT INTO klijenti
                (id, ime, prezime, email, slika, datum_rodjenja, telefon, drzava, adresa, grad, postanski_broj, vozila, registracija, tip_vozila) 
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """
                kursor.execute(upit, vrednosti)
            
                radnici_iz_forme_lista = request.form.getlist("radnik_id[]")
            
                for radnik_id in radnici_iz_forme_lista:
                    kursor.execute(
                    """
                    INSERT INTO radnik_klijent (klijent_id, radnik_id)
                    VALUES (%s, %s)
                    """,
                    (id, radnik_id)
                )
            
                konekcija.commit()

            except Exception as e:
                
                konekcija.rollback()
                raise e

            return redirect(url_for('render_klijenti'))

@app.route('/klijent_brisanje/<id>', methods=["POST"]) 
def klijent_brisanje(id):
   
    if ulogovan():
        

       
        if request.form.get('action') == 'obrisi_klijenta_korisnika':
            
            try:
                kursor.execute("DELETE FROM klijenti WHERE id = %s", (id,))
                kursor.execute("DELETE FROM korisnici WHERE id = %s", (id,))
                konekcija.commit()
            except Exception as e:
                print('Greska pri brisanju klijent+korisnik:', e)

        elif request.form.get('action') == 'obrisi_klijenta':
            
            
            try:
                kursor.execute("DELETE FROM klijenti WHERE id = %s", (id,))
                konekcija.commit()
            except Exception as e:
                print('Greska pri brisanju radnika:', e)

        next_page = request.form.get('next', 'klijenti')
        if next_page == 'korisnici': 
            return redirect(url_for('render_korisnici'))
        return redirect(url_for('render_klijenti'))

@app.route('/klijent_self', methods=['GET'])
def klijent_self():
    if ulogovan():

        ulogovani_id = session.get("ulogovani_korisnik_id")

        kursor_info = konekcija.cursor(dictionary=True, buffered=True)

        upit = "SELECT * FROM klijenti WHERE id = %s"
        kursor_info.execute(upit, (ulogovani_id,))
        klijent = kursor_info.fetchone()

        if not klijent:
            return "Nemate kreiranog klijenta", 404
        
        upit = """
        SELECT r.*
        FROM radnici r
        JOIN radnik_klijent rk ON rk.radnik_id = r.id
        WHERE rk.klijent_id = %s
        """
        kursor_info.execute(upit, (ulogovani_id,))
        radnici_klijenta = kursor_info.fetchall()
        
        kursor_info.close()
            

        return render_template("klijent_info.html", klijent=klijent, radnici_klijenta=radnici_klijenta)

@app.route('/klijent_info/<id>', methods=['GET'])
def render_klijent_info(id):
    if ulogovan():
        
        kursor_info = konekcija.cursor(dictionary=True, buffered=True)
        
        upit = "SELECT * FROM klijenti WHERE id = %s"
        kursor_info.execute(upit, (id,))
        klijent = kursor_info.fetchone()

        upit = """
        SELECT r.*
        FROM radnici r
        JOIN radnik_klijent rk ON rk.radnik_id = r.id
        WHERE rk.klijent_id = %s
        """
        kursor_info.execute(upit, (id,))
        radnici_klijenta = kursor_info.fetchall()

        kursor_info.close()

        return render_template('klijent_info.html',klijent=klijent,radnici_klijenta=radnici_klijenta)
    
@app.route('/klijent_izmena/<id>', methods=['GET', 'POST'])
def render_klijent_izmena(id):
    if ulogovan():
        if request.method == 'GET':

            kursor_izmena = konekcija.cursor(dictionary=True, buffered=True)
        
            upit = "SELECT * FROM klijenti WHERE id = %s"
            kursor_izmena.execute(upit, (id,))
            klijent = kursor_izmena.fetchone()

            upit = """
            SELECT r.*
            FROM radnici r
            JOIN radnik_klijent rk ON rk.radnik_id = r.id
            WHERE rk.klijent_id = %s
            """
            kursor_izmena.execute(upit, (id,))
            radnici_klijenta = kursor_izmena.fetchall()

            kursor_izmena.close()

            upit_radnici = "SELECT * FROM radnici"
            kursor.execute(upit_radnici)
            radnici = kursor.fetchall() or []
        
            return render_template("klijent_izmena.html", klijent=klijent, radnici=radnici, radnici_klijenta=radnici_klijenta)
        
        if request.method == 'POST':
            forma = request.form

            upit = """
            UPDATE klijenti
            SET ime = %s, prezime = %s, email = %s, slika = %s, datum_rodjenja = %s,
            telefon = %s, drzava = %s, adresa = %s, grad = %s,
            postanski_broj = %s, vozila = %s, registracija = %s, tip_vozila = %s
            WHERE id = %s
            """
            
            
            naziv_slike = forma.get('stara_slika', '')  
            file = request.files.get('slika')
            if file and file.filename:
                filename = secure_filename(file.filename)
                unique_name = f"{uuid.uuid4().hex}_{filename}"
                os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
                file.save(os.path.join(app.config['UPLOAD_FOLDER'], unique_name))
                naziv_slike = unique_name
            
            
            try:
            
                vrednosti = (
                
                    forma['ime'],
                    forma['prezime'],
                    forma['email'],
                    naziv_slike,
                    forma['datum_rodjenja'],
                    forma['telefon'],
                    forma['drzava'],
                    forma['adresa'],
                    forma['grad'],
                    forma['postanski_broj'],
                    forma['vozila'],
                    forma['registracija'],
                    forma['tip_vozila'],
                    id
                )

                kursor.execute(upit, vrednosti)
            
                radnici_iz_forme_lista = request.form.getlist("radnik_id[]")
            
                for radnik_id in radnici_iz_forme_lista:
                    kursor.execute(
                    """
                    INSERT INTO radnik_klijent (klijent_id, radnik_id)
                    VALUES (%s, %s)
                    """,
                    (id, radnik_id)
                )
            
                konekcija.commit()

            except Exception as e:
                konekcija.rollback()
                raise e

            return redirect(url_for('render_klijenti'))
        
@app.route('/radnik_klijent_brisanje/<id_prvi>/<id_drugi>', methods=['POST'])
def radnik_klijent_brisanje(id_prvi,id_drugi):
    if ulogovan():
        upit = """
        DELETE FROM radnik_klijent
        WHERE (radnik_id = %s AND klijent_id = %s)
        OR (radnik_id = %s AND klijent_id = %s)
        """

        try:
            kursor.execute(upit, (id_prvi, id_drugi, id_drugi, id_prvi))
            konekcija.commit()
        except Exception as e:
            konekcija.rollback()
            raise e
    
        return redirect(request.referrer)

app.run(debug=True)