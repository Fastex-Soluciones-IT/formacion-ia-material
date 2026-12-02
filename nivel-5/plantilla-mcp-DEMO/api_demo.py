#!/usr/bin/env python3
"""API DEMO de B5.1: GET /instalaciones/{codigo} con datos inventados. Solo stdlib y solo en este equipo.
Uso: DEMO_API_KEY=<clave de prueba> python3 api_demo.py [puerto]
Puerto por defecto: 8765. En la otra terminal: DEMO_API_URL=http://127.0.0.1:<puerto> y la misma DEMO_API_KEY."""
import hmac, json, os, sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

DATOS = {"DEMO-001": {"codigo": "DEMO-001", "potencia_kw": 99.5, "estado": "en servicio"},
         "DEMO-002": {"codigo": "DEMO-002", "potencia_kw": 15.0, "estado": "en tramitación"}}
CLAVE = os.environ["DEMO_API_KEY"]


class API(BaseHTTPRequestHandler):
    def do_GET(self):
        if not hmac.compare_digest(self.headers.get("Authorization", "").encode(), f"Bearer {CLAVE}".encode()):
            return self.responder(401, {"error": "no autorizado"})
        dato = DATOS.get(self.path.removeprefix("/instalaciones/")) if self.path.startswith("/instalaciones/") else None
        self.responder(200, dato) if dato else self.responder(404, {"error": "no existe"})

    def responder(self, codigo, cuerpo):
        b = json.dumps(cuerpo, ensure_ascii=False).encode()
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)


ThreadingHTTPServer(("127.0.0.1", int(sys.argv[1]) if len(sys.argv) > 1 else 8765), API).serve_forever()
