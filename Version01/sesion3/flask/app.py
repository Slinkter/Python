"""Micro-API local en Flask para análisis determinista de sentimiento por léxico."""

import re

from flask import Flask, Response, jsonify, request

app = Flask(__name__)

PALABRAS_POSITIVAS: dict[str, int] = {
    "bien": 1,
    "bueno": 1,
    "buena": 1,
    "buenos": 1,
    "buenas": 1,
    "excelente": 2,
    "genial": 2,
    "chido": 2,
    "chidos": 2,
    "chida": 2,
    "chidas": 2,
    "gusta": 1,
    "encanta": 2,
    "increible": 2,
    "maravilloso": 2,
    "feliz": 2,
    "util": 1,
    "claro": 1,
    "facil": 1,
    "reproducible": 1,
    "good": 1,
    "great": 2,
    "amazing": 2,
    "awesome": 2,
    "love": 2,
    "like": 1,
    "nice": 1,
    "happy": 2,
    "excellent": 2,
    "helpful": 1,
}

PALABRAS_NEGATIVAS: dict[str, int] = {
    "mal": -1,
    "malo": -1,
    "mala": -1,
    "malos": -1,
    "malas": -1,
    "pesimo": -2,
    "horrible": -2,
    "terrible": -2,
    "odio": -2,
    "detesto": -2,
    "lento": -1,
    "roto": -1,
    "error": -1,
    "falla": -1,
    "triste": -2,
    "aburrido": -1,
    "dificil": -1,
    "bad": -1,
    "worst": -2,
    "awful": -2,
    "miserable": -2,
    "hate": -2,
    "broken": -1,
    "slow": -1,
    "sad": -2,
    "dislike": -1,
}

NEGADORES: set[str] = {"no", "nunca", "jamas", "tampoco", "not", "never"}
INTENSIFICADORES: set[str] = {"muy", "bien", "super", "really", "very"}


def _normalizar_token(token: str) -> str:
    """Normaliza acentos básicos y convierte a minúsculas."""
    reemplazos = str.maketrans("áéíóúü", "aeiouu")
    return token.lower().translate(reemplazos)


def analizar_sentimiento(texto: str) -> dict[str, object]:
    """Calcula un puntaje determinista y una etiqueta de sentimiento por léxico.

    Args:
        texto: Cadena de entrada en español o inglés.

    Returns:
        Diccionario con el texto original, puntaje entero y etiqueta
        (``"positivo"``, ``"neutro"`` o ``"negativo"``).
    """
    tokens_crudos = re.findall(r"[a-zA-ZáéíóúüñÁÉÍÓÚÜÑ]+", texto)
    tokens = [_normalizar_token(tok) for tok in tokens_crudos]

    score = 0
    for idx, token in enumerate(tokens):
        peso = PALABRAS_POSITIVAS.get(token) or PALABRAS_NEGATIVAS.get(token) or 0
        if peso == 0:
            continue

        ventana = tokens[max(0, idx - 3) : idx]
        if any(neg in NEGADORES for neg in ventana):
            peso = -peso
        elif any(intens in INTENSIFICADORES for intens in ventana):
            peso = peso * 2 if abs(peso) == 1 else peso

        score += peso

    if score > 0:
        etiqueta = "positivo"
    elif score < 0:
        etiqueta = "negativo"
    else:
        etiqueta = "neutro"

    return {
        "texto": texto,
        "score": score,
        "etiqueta": etiqueta,
    }


@app.route("/sentiment", methods=["GET"])
def sentiment() -> Response:
    """Endpoint HTTP GET ``/sentiment`` que recibe el parámetro ``text``."""
    texto = request.args.get("text", "")
    return jsonify(analizar_sentimiento(texto))


@app.route("/", methods=["GET"])
def index() -> Response:
    """Endpoint raíz informativo compatible con consultas de ejemplo."""
    texto = request.args.get("text")
    if texto is not None:
        return jsonify(analizar_sentimiento(texto))
    return jsonify(
        {
            "servicio": "API local de análisis de sentimiento",
            "uso": "/sentiment?text=tu+texto",
        }
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
