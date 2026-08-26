from flask import Flask, redirect, url_for, session, request, render_template
from authlib.integrations.flask_client import OAuth
import mysql.connector
from werkzeug.security import check_password_hash

app = Flask(__name__)
app.secret_key = 'your_flask_secret_key'  # ⚠️ Use environment variable in production

# MySQL Database Configuration
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': '!234@anuS',  # ⚠️ Use environment variable in production
    'database': 'iam_portal'
}

def get_db_connection():
    return mysql.connector.connect(**db_config)

# Okta OIDC Setup
OKTA_CLIENT_ID = '0oa16tx32zjpK0rDJ698'
OKTA_CLIENT_SECRET = 'ZrLdz9PIpPa1KzE_6Y1DFBzPQrMF1RR9_xecRJ4440M-Jit3vgXn8DWE43kiPlXy'
OKTA_DOMAIN = 'https://trial-2416986.okta.com'

oauth = OAuth(app)
okta = oauth.register(
    name='okta',
    client_id=OKTA_CLIENT_ID,
    client_secret=OKTA_CLIENT_SECRET,
   server_metadata_url=f'{OKTA_DOMAIN}/.well-known/openid-configuration',
    client_kwargs={'scope': 'openid profile email'}
)

# ---------------- ROUTES ---------------- #

@app.route('/')
def home():
    user = session.get('user')
    if user:
        return render_template('dashboard.html', user=user)
    return render_template('login.html')

# Local DB Login
@app.route('/login', methods=['POST'])
def login_local():
    username = request.form['username']
    password = request.form['password']
    ip_addr = request.remote_addr

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT id, username, email, password_hash FROM users WHERE username = %s", (username,))
    user_record = cursor.fetchone()

    if user_record and check_password_hash(user_record['password_hash'], password):
        session['user'] = {
            'id': user_record['id'],
            'username': user_record['username'],
            'email': user_record['email']
        }
        cursor.execute(
            "INSERT INTO login_log (user_id, ip_address, status) VALUES (%s, %s, %s)",
            (user_record['id'], ip_address, 'success')
        )
        conn.commit()
        cursor.close()
        conn.close()
        return redirect('/')
    else:
        if user_record:
            cursor.execute(
                "INSERT INTO login_log (user_id, ip_address, status) VALUES (%s, %s, %s)",
                (user_record['id'], ip_address, 'failure')
            )
            conn.commit()
        cursor.close()
        conn.close()
        return render_template('login.html', error="Invalid credentials")

# Okta Login
@app.route('/login/okta')
def login_okta():
    redirect_uri = url_for('authorize', _external=True)
    return okta.authorize_redirect(redirect_uri)

@app.route('/authorization-code/callback')
def authorize():
    
    token = okta.authorize_access_token()
    userinfo = okta.userinfo()
    email = userinfo.get('email')
    username = userinfo.get('preferred_username')
    ip_addr = request.remote_addr

    session['user'] = userinfo

    # Sync Okta User & Log Attempt into MySQL
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id FROM users WHERE email = %s", (email,))
    user_record = cursor.fetchone()

    if not user_record:
        cursor.execute(
            "INSERT INTO users (username, email, password_hash, status) VALUES (%s, %s, %s, %s)",
            (username, email, 'OKTA_SSO_EXTERNAL', 'active')
        )
        conn.commit()
        user_id = cursor.lastrowid
    else:
        user_id = user_record[0]

    cursor.execute(
        "INSERT INTO login_log (user_id, ip_address, status) VALUES (%s, %s, %s)",
        (user_id, ip_addr,'success')
    )
    conn.commit()

    cursor.close()
    conn.close()

    return redirect('/')

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/')

if __name__ == '__main__':
    app.run(port=5000, debug=True)
