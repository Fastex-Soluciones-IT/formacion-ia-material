import hmac
import json
import os
import urllib.error
import urllib.parse
import urllib.request

from pydantic import AnyHttpUrl

from mcp.server import MCPServer
from mcp.server.auth.provider import AccessToken, TokenVerifier
from mcp.server.auth.settings import AuthSettings
from mcp.server.mcpserver.exceptions import ToolError

RESOURCE = os.environ["MCP_PUBLIC_URL"]
API_URL = os.environ["DEMO_API_URL"]
API_KEY = os.environ["DEMO_API_KEY"]


class VerificadorDemo(TokenVerifier):
    """Solo para la demo. En producción, el token se valida con el servidor de identidad."""

    async def verify_token(self, token: str) -> AccessToken | None:
        if hmac.compare_digest(token, os.environ["DEMO_MCP_TOKEN"]):
            return AccessToken(token=token, client_id="demo", scopes=["instalaciones:leer"], resource=RESOURCE)
        return None


mcp = MCPServer(
    "Instalaciones DEMO",
    token_verifier=VerificadorDemo(),
    auth=AuthSettings(
        issuer_url=AnyHttpUrl(os.environ["AUTH_ISSUER_URL"]),
        resource_server_url=AnyHttpUrl(RESOURCE),
        required_scopes=["instalaciones:leer"],
        validate_token_resource=True,
    ),
)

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
    mcp.run(transport="streamable-http")
