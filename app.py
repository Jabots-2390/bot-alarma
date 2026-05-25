from flask import Flask, request
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
from datetime import datetime

app = Flask(__name__)

EMAIL_ORIGEN = os.environ.get('EMAIL_ORIGEN')
EMAIL_CONTRASENA = os.environ.get('EMAIL_CONTRASENA')
EMAIL_DESTINO = os.environ.get('EMAIL_DESTINO')

def enviar_correo(asunto, mensaje):
    msg = MIMEMultipart()
    msg['From'] = EMAIL_ORIGEN
    msg['To'] = EMAIL_DESTINO
    msg['Subject'] = asunto
    msg.attach(MIMEText(mensaje, 'plain'))
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
        server.login(EMAIL_ORIGEN, EMAIL_CONTRASENA)
        server.sendmail(EMAIL_ORIGEN, EMAIL_DESTINO, msg.as_string())

@app.route('/alarma', methods=['POST'])
def recibir_alarma():
    hora = datetime.now().strftime('%d/%m/%Y %H:%M:%S')
    asunto = f'Alarma activada - {hora}'
    mensaje = f'Tu alarma se activó el {hora}.\n\nMensaje automático de tu bot.'
    enviar_correo(asunto, mensaje)
    return 'OK', 200

@app.route('/', methods=['GET'])
def inicio():
    return 'Bot de alarma activo', 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)