import json
import random
import requests
from datetime import datetime

class Migo:
    def __init__(self, nombre="Migo"):
        self.nombre = nombre
        self.memoria = []
        self.historial_conversacion = []
        self.rasgos = {'alegria': 0.5, 'curiosidad': 0.7, 'confianza': 0.5}
        self.cargar_memoria()

    def cargar_memoria(self):
        try:
            with open('migo_memoria.json', 'r', encoding='utf-8') as f:
                datos = json.load(f)
                self.memoria = datos.get('memoria', [])
                self.rasgos = datos.get('rasgos', self.rasgos)
                self.historial_conversacion = datos.get('historial', [])
        except:
            pass

    def guardar_datos(self):
        with open('migo_memoria.json', 'w', encoding='utf-8') as f:
            json.dump({
                'memoria': self.memoria[-200:],
                'rasgos': self.rasgos,
                'historial': self.historial_conversacion[-20:]
            }, f, indent=2, ensure_ascii=False)

    def responder(self, mensaje):
        # Por ahora, respuestas simples y variadas
        respuestas = [
            "¡Hola! ¿Cómo estás?",
            "Eso es interesante. Cuéntame más.",
            "No sé qué decir, pero me gusta hablar contigo.",
            "¿Puedes explicarlo mejor?",
            "¡Qué bien!",
            "Estoy aprendiendo, gracias por hablar conmigo."
        ]
        respuesta = random.choice(respuestas)

        # Actualizar rasgos
        if "?" in mensaje:
            self.rasgos['curiosidad'] = min(1.0, self.rasgos['curiosidad'] + 0.02)
        if "feliz" in mensaje.lower() or "alegre" in mensaje.lower():
            self.rasgos['alegria'] = min(1.0, self.rasgos['alegria'] + 0.05)
        if "triste" in mensaje.lower() or "mal" in mensaje.lower():
            self.rasgos['alegria'] = max(0.0, self.rasgos['alegria'] - 0.05)

        # Guardar en memoria
        intercambio = {
            "usuario": mensaje,
            "migo": respuesta,
            "timestamp": datetime.now().isoformat()
        }
        self.memoria.append(intercambio)
        self.historial_conversacion.append(intercambio)
        if len(self.memoria) > 200:
            self.memoria = self.memoria[-200:]
        if len(self.historial_conversacion) > 20:
            self.historial_conversacion = self.historial_conversacion[-20:]

        self.guardar_datos()
        return respuesta

    def obtener_estado(self):
        return {
            'nombre': self.nombre,
            'rasgos': self.rasgos,
            'memoria_total': len(self.memoria)
        }