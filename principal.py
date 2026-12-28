from PIL import Image, ImageOps
from pathlib import Path
from struct import error as ErroDeFormato
from saida_segura import salvar_codificado

def criar(entradas, saida, duracao=200, repeticoes=0):
    if not entradas:
        raise ValueError('Informe imagens')
    if not 1 <= duracao <= 655350 or not 0 <= repeticoes <= 65535:
        raise ValueError('Use duração de 1 a 655350 ms e repetições de 0 a 65535.')
    if Path(saida).suffix.lower() != '.gif':
        raise ValueError('Saída deve ser GIF')
    if any((Path(x).resolve() == Path(saida).resolve() for x in entradas)):
        raise ValueError('Arquivos devem ser distintos')
    quadros = []
    for x in entradas:
        with Image.open(x) as im:
            quadros.append(ImageOps.exif_transpose(im).convert('RGBA'))
    if any((im.size != quadros[0].size for im in quadros)):
        raise ValueError('Imagens devem ter o mesmo tamanho')
    salvar_codificado(quadros[0], saida, "GIF", save_all=True, append_images=quadros[1:],
                      duration=duracao, loop=repeticoes, disposal=2)
if __name__ == '__main__':
    import argparse
    p = argparse.ArgumentParser(description='Criar GIF')
    p.add_argument('saida')
    p.add_argument('entradas', nargs='+')
    p.add_argument('--duracao', type=int, default=200)
    p.add_argument('--repeticoes', type=int, default=0)
    a = p.parse_args()
    try:
        criar(a.entradas, a.saida, a.duracao, a.repeticoes)
    except FileExistsError:
        p.exit(1, 'Erro: a saída já existe. Escolha outro nome.\n')
    except FileNotFoundError:
        p.exit(1, 'Erro: confira os arquivos de entrada e a pasta de saída.\n')
    except ValueError as exc:
        p.exit(1, f'Erro: {exc}\n')
    except (OSError, EOFError, SyntaxError, OverflowError, ErroDeFormato, Image.DecompressionBombError):
        p.exit(1, 'Erro: confira se as imagens são válidas e a pasta permite gravação.\n')
