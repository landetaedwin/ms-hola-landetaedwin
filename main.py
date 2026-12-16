import os
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit
from urllib.request import urlopen

PORT = int(os.environ.get("PORT", "8000"))
# Dirección base de ms-chao, sin /chao. En OpenShift llega desde el ConfigMap.
CHAO_URL = os.environ.get("CHAO_URL", "").rstrip("/")


class HolaHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = urlsplit(self.path).path
        if path == "/live":
            # No consulta a ms-chao: si ms-chao cae, no hay que reiniciar ms-hola.
            self.responder(200, "ok")
        elif path == "/hola":
            self.saludar()
        else:
            self.responder(404, "no encontrado")

    def saludar(self):
        try:
            with urlopen(f"{CHAO_URL}/chao", timeout=3) as response:
                respuesta = response.read().decode("utf-8")
        except OSError as error:  # incluye URLError, HTTPError y timeout
            print(f"Error llamando a {CHAO_URL}/chao: {error}", flush=True)
            self.responder(502, "ms-chao no responde")
            return
        self.responder(200, f"hola -> {respuesta}")

    def responder(self, status, message):
        body = message.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    if not CHAO_URL:
        sys.exit("Falta la variable de entorno CHAO_URL (ejemplo: http://localhost:8001)")
    print(f"ms-hola escuchando en el puerto {PORT}, CHAO_URL={CHAO_URL}", flush=True)
    ThreadingHTTPServer(("0.0.0.0", PORT), HolaHandler).serve_forever()
