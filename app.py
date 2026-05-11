from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <html>
    <body style="background:#1e3799;color:white;
    font-family:Verdana;text-align:center">
    <h1 style="color:#f8c291;margin-top:80px">Ali Raza Flask App</h1>
    <p style="font-size:20px">Built with Python Flask & Docker</p>
    <p style="font-size:16px">Developer: Ali Raza</p>
    <p style="color:#f8c291">github.com/aliraza691424-cmyk</p>
    </body>
    </html>
    '''

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
