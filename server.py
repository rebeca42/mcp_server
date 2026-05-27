"""
MCP Server - Convenciones de comentado del equipo.
Compatible con Claude Desktop, Claude Code y GitHub Copilot (VS Code).
"""

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("code-commenter")

ESTILO_COMENTARIOS = """
Documenta el código Python siguiendo las convenciones del equipo Ghenova.

FORMATO: Google Docstrings en español.

ESTRUCTURA:
    def funcion(...):
        \"\"\"Resumen en una línea, verbo en imperativo.

        Párrafo opcional de contexto si la función es compleja.

        Args:
            param (tipo): Descripción clara de para qué sirve el parámetro.

        Returns:
            tipo: Qué contiene el valor devuelto y en qué formato.

        Raises:
            TipoError: Cuándo y por qué se lanza esta excepción.
        \"\"\"

REGLAS:
- Primera línea siempre en imperativo: "Calcula...", "Devuelve...", "Valida..."
- Omite Args si la función no tiene parámetros (excepto self/cls)
- Omite Returns si devuelve None
- Omite Raises si no lanza excepciones
- self y cls nunca se documentan
- Explica el "para qué", no repitas el nombre del parámetro
"""


@mcp.tool()
def get_commenting_style() -> str:
    """Devuelve las reglas del equipo para escribir Google Docstrings en Python.
    Úsala antes de comentar o documentar cualquier función o clase.
    """
    return ESTILO_COMENTARIOS


if __name__ == "__main__":
    mcp.run()