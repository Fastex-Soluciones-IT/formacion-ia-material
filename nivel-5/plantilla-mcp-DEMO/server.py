import json
import os
import urllib.error
import urllib.parse
import urllib.request

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

API_URL = os.environ["DEMO_API_URL"]
API_KEY = os.environ["DEMO_API_KEY"]

mcp = MCPServer("Instalaciones DEMO")


@mcp.tool()
def consultar_instalacion(codigo: str) -> dict:
    """Devuelve el código, la potencia en kW y el estado de una instalación
    de la API interna de demostración, por ejemplo DEMO-001. Solo lectura."""
    peticion = urllib.request.Request(
        f"{API_URL}/instalaciones/{urllib.parse.quote(codigo, safe='')}",
        headers={"Authorization": f"Bearer {API_KEY}"},
    )
    try:
        with urllib.request.urlopen(peticion, timeout=10) as respuesta:
            datos = json.load(respuesta)
    except urllib.error.HTTPError as error:
        if error.code == 404:
            raise ToolError(f"No existe ninguna instalación con el código {codigo}.")
        raise ToolError(f"La API de demostración respondió con el error {error.code}.")
    return {"codigo": datos["codigo"], "potencia_kw": datos["potencia_kw"], "estado": datos["estado"]}


if __name__ == "__main__":
    mcp.run()
