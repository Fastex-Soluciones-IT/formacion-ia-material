# Plantilla de MCP (copia DEMO)

DEMO · DATOS FICTICIOS. Material del vídeo B5.1. La API de ejemplo solo escucha en tu equipo (127.0.0.1).

Requisitos: Linux o WSL, `uv`, Python 3.11 o superior y, para el inspector, Node.js.

1. Crea el proyecto: `uv init mcp-instalaciones-demo`, entra en la carpeta y ejecuta `uv add "mcp[cli]"`.
2. Copia en ella `server.py`, `server_http.py`, `.mcp.json` y `api_demo.py`.
3. Inventa una clave de prueba cualquiera y ponla en `DEMO_API_KEY`. No uses ninguna clave real.
4. En una terminal: `python3 api_demo.py`.
5. En otra: `export DEMO_API_URL=http://127.0.0.1:8765`, la misma `DEMO_API_KEY`, y sigue las escenas 6 y 7 (inspector y Claude Code).

Prueba con `DEMO-001` (existe) y `DEMO-999` (no existe).

`server_http.py` (escena 8) necesita además `MCP_PUBLIC_URL`, `AUTH_ISSUER_URL` y `DEMO_MCP_TOKEN`, con valores de prueba.
Antes de usar algo así en producción, repasa `LISTA-DE-COMPROBACION.md` y habla con tu equipo de IT.
