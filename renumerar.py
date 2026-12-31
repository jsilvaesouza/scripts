import re
import sys
from pathlib import Path


def renumerar_oitavas(html: str) -> tuple[str, int, bool]:
    padrao_bloco = re.compile(
        r'(<!--.*?-->)|(<p>\s*<b>)(\s*\d*\s*)(</b>\s*</p>\s*<p\s+class="oitava">)',
        re.DOTALL | re.IGNORECASE,
    )

    contador = 0
    alterado = False

    def substituir(match: re.Match) -> str:
        nonlocal contador, alterado
        if match.group(1) is not None:
            return match.group(1)

        contador += 1
        prefixo = match.group(2)
        numero_atual = match.group(3).strip()
        sufixo = match.group(4)
        esperado = str(contador)

        if numero_atual != esperado:
            alterado = True
            return f"{prefixo}{esperado}{sufixo}"
        return match.group(0)

    novo_html = padrao_bloco.sub(substituir, html)
    return novo_html, contador, alterado


def main() -> None:
    if len(sys.argv) < 2:
        print("Uso: python3 renumerar_oitavas.py <arquivo.html>")
        sys.exit(1)

    caminho = Path(sys.argv[1])
    if not caminho.is_file():
        print(f"Erro: arquivo '{caminho}' não encontrado.")
        sys.exit(1)

    conteudo = caminho.read_text(encoding="utf-8")
    novo_conteudo, total, alterado = renumerar_oitavas(conteudo)

    if total == 0:
        print("Nenhuma oitava encontrada no padrão esperado.")
        return

    if alterado:
        caminho.write_text(novo_conteudo, encoding="utf-8")
        print(f"Sequência ajustada: {total} oitavas renumeradas em '{caminho.name}'.")
    else:
        print(f"Tudo certo: as {total} oitavas já estão numeradas em ordem.")


if __name__ == "__main__":
    main()
