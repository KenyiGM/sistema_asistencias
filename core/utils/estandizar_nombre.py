def modificar_texto(texto: str) -> str:
    texto = texto.strip()
    texto = texto.replace("_", " ")
    texto = " ".join(texto.split())
    return texto.title()
