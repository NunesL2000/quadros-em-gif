"""Prepara uma imagem e publica o nome de saída de forma exclusiva."""
import os
import sys
from pathlib import Path
from tempfile import NamedTemporaryFile


def salvar_codificado(imagem, destino, formato, **opcoes):
    destino = Path(destino)
    temporario = None
    try:
        with NamedTemporaryFile(dir=destino.parent, prefix=".contribuidor-imagem-",
                                suffix=".tmp", delete=False) as arquivo:
            temporario = Path(arquivo.name)
            imagem.save(arquivo, format=formato, **opcoes)
            arquivo.flush()
            os.fsync(arquivo.fileno())
        os.link(temporario, destino)
    finally:
        if temporario is not None:
            try:
                temporario.unlink(missing_ok=True)
            except OSError:
                try:
                    print(f"Limpeza pendente do temporário {temporario.name}", file=sys.stderr)
                except (OSError, ValueError):
                    pass
