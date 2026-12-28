# Quadros em GIF

Versão inicial em desenvolvimento.

Cria GIFs animados a partir de uma sequência de imagens de mesmas dimensões.

Ferramenta local. Requer Python 3.13 e Pillow instalado.

Uso: `python principal.py animacao.gif quadro1.png quadro2.png --duracao 300`. Consulte `python principal.py --help`.

Teste: `python teste.py`.

Os quadros devem ter as mesmas dimensões. O formato GIF limita as cores e registra tempos em centésimos de segundo. Use `--duracao` em milissegundos de 1 a 655350, preferindo múltiplos de 10. O parâmetro `--repeticoes` aceita de 0 a 65535. Zero indica repetição contínua.

Uma entrada inválida ou ausente gera uma mensagem curta no terminal.

A ferramenta recusa um destino já existente. Escolha um nome novo para cada exportação.

## Dependência verificada

O processamento foi testado com Python 3.13 e Pillow 12.0.0. A biblioteca é externa e não acompanha o projeto.

## Evidência de teste

A suíte e os ensaios com Python 3.13.3 e Pillow 12.0.0 no Windows verificaram dois quadros, tempos, repetição e falhas induzidas de codificação, sincronização, criação e limpeza.

## Pendências e privacidade

O destino é criado por link físico exclusivo após finalizar e sincronizar um temporário. Volumes sem suporte recusam a operação sem criar o destino. A limpeza bloqueada ou a interrupção abrupta pode deixar um temporário. O teste local não abrange outros volumes ou perda de energia. Cada entrada fornece seu primeiro quadro. Pillow pode combinar quadros iguais, limitar cores e quantizar tempos em passos de 10 ms. Se a duração combinada exceder 655350 ms, a codificação pode falhar. Preserve as imagens originais.

## Contribuição e licença

Use imagens próprias ou sintéticas. Pillow é dependência externa MIT-CMU e não acompanha o ZIP. Consulte a [licença MIT](LICENSE).
