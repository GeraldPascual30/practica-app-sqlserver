from flask import Flask
import pyodbc
import time

app = Flask(__name__)

def conectar():
    for i in range(10):
        try:
            conn = pyodbc.connect(
                "DRIVER={ODBC Driver 18 for SQL Server};"
                "SERVER=db,1433;"
                "DATABASE=master;"
                "UID=sa;"
                "PWD=YourStrong!Passw0rd;"
                "Encrypt=no;"
                "TrustServerCertificate=yes;"
            )
            return conn
        except:
            time.sleep(2)
    return None


@app.route("/")
def home():

    conn = conectar()

    if conn is None:
        return "<h2>No se pudo conectar a SQL Server</h2>"

    cursor = conn.cursor()
    cursor.execute("SELECT @@VERSION")
    row = cursor.fetchone()

    return f"""
    <html>
    <head>
    <title>App + SQL Server</title>

    <style>
    body {{
        font-family: Arial;
        background:#f4f6f9;
        display:flex;
        justify-content:center;
        align-items:center;
        height:100vh;
        margin:0;
    }}

    .card {{
        background:white;
        padding:40px;
        border-radius:10px;
        width:500px;
        box-shadow:0 10px 25px rgba(0,0,0,0.1);
    }}

    h1 {{
        text-align:center;
    }}

    .status {{
        color:green;
        text-align:center;
        margin-bottom:20px;
        font-weight:bold;
    }}

    .info p {{
        margin:6px 0;
    }}
    </style>

    </head>

    <body>

    <div class="card">

    <h1>Aplicación Web</h1>

    <div class="status">
    🟢 Conexión exitosa a SQL Server
    </div>

    <div class="info">

    <p><b>Práctica:</b> Aplicación Web con Base de Datos</p>
    <p><b>Tecnologías:</b> Python, Flask, Docker, SQL Server</p>
    <p><b>Estudiante:</b> Gerald Pascual</p>
    <p><b>Materia:</b> Electiva 2</p>
    <p><b>Puerto:</b> 8081</p>

    </div>

    </div>

    </body>
    </html>
    """


app.run(host="0.0.0.0", port=5000)