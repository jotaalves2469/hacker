from flask import Flask, request
import base64

app = Flask(__name__)

@app.route('/capture', methods=['POST'])
def capture():
    data = request.json
    with open('data.txt', 'a') as f:
        f.write(str(data) + '\n')
    return "Dados recebidos"

@app.route('/dados')
def mostrar_dados():
    try:
        with open('data.txt', 'r') as f:
            return f.read()
    except:
        return "Nenhum dado capturado ainda"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)