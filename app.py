from flask import Flask, render_template, request
import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analizar', methods=['POST'])
def analizar():
    url = request.form['url']
    resultado = {}
    try:
        r = requests.get(url, timeout=5, verify=False)
        resultado['status'] = r.status_code
        resultado['servidor'] = r.headers.get('Server', 'No detectado')
        resultado['xframe'] = r.headers.get('X-Frame-Options', '❌ Faltante')
        resultado['xss'] = r.headers.get('X-XSS-Protection', '❌ Faltante')
        resultado['hsts'] = r.headers.get('Strict-Transport-Security', '❌ Faltante')
        resultado['csp'] = r.headers.get('Content-Security-Policy', '❌ Faltante')
        resultado['url'] = url
    except Exception as e:
        resultado['error'] = str(e)
    return render_template('index.html', resultado=resultado)

if __name__ == '__main__':
    app.run(debug=True)