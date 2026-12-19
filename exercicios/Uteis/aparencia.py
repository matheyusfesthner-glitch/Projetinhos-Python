from rich import print


def exibir(texto="", opcional=False):
    """Exibe o texto centralizado entre linhas de '='."""
    linhas = texto.splitlines() or [""]
    largura = max(30, max(len(linha) for linha in linhas))

    print("=" * largura)
    for linha in linhas:
        print(f"[blue]{linha:^{largura}}[/]")
    if not opcional:
        print("=" * largura)


def menu(lista):
    print("=" * 30)
    for c, item in enumerate(lista, start=1):
        print(f"[yellow]{c}-[green]{item}[/]")
    print("=" * 30)