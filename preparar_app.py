"""Monta o aplicativo Expo a partir do pacote original e da revisão versionada."""

from pathlib import Path
from shutil import copyfile
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import json

RAIZ = Path(__file__).resolve().parent


def montar(destino):
    if destino.exists():
        raise FileExistsError(
            f"{destino} já existe. Escolha outra pasta para preservar suas mudanças."
        )
    with TemporaryDirectory(dir=destino.parent) as temp:
        with ZipFile(RAIZ / "Etapa_3/projeto-checker-news.zip") as pacote:
            pacote.extractall(temp)
        app = Path(temp) / "projeto-checker-news"
        src = app / "src"
        for nome, pasta in [("newsApi.js", "servicos"), ("ResultScreen.js", "paginas")]:
            copyfile(RAIZ / nome, src / pasta / nome)
        config = app / "app.json"
        dados = json.loads(config.read_text(encoding="utf-8"))
        dados["expo"]["name"] = "Checker News"
        config.write_text(
            json.dumps(dados, ensure_ascii=False, indent=2), encoding="utf-8"
        )

        def substituir(caminho, antes, depois):
            texto = caminho.read_text(encoding="utf-8")
            if antes not in texto:
                raise ValueError(f"Pacote incompatível com a revisão em {caminho.name}")
            caminho.write_text(texto.replace(antes, depois), encoding="utf-8")

        # Restringe apenas a entrada. O serviço também valida consultas externas.
        substituir(
            src / "componentes/SearchBar.js",
            "placeholder=",
            'maxLength={200}\n        accessibilityLabel="Assunto para pesquisar"\n        placeholder=',
        )
        substituir(src / "componentes/SearchBar.js", "Verificar", "Buscar fontes")
        substituir(
            src / "paginas/HomeScreen.js",
            "salvarPesquisa(texto, uid)",
            "salvarPesquisa(texto.trim(), uid)",
        )
        substituir(
            src / "paginas/HomeScreen.js", "noticia: texto,", "noticia: texto.trim(),"
        )
        substituir(
            src / "paginas/AboutScreen.js",
            "utilizando Expo e as APIs GNews e NewsAPI.",
            "com Expo para comparar matérias jornalísticas.",
        )

        # O arquivo original traz a configuração pública de um projeto específico.
        firebase = src / "servicos/firebase.js"
        texto = firebase.read_text(encoding="utf-8")
        firebase.write_text(
            """export const firebaseConfig = {
  apiKey: process.env.EXPO_PUBLIC_FIREBASE_API_KEY,
  projectId: process.env.EXPO_PUBLIC_FIREBASE_PROJECT_ID,
};

""" + texto[texto.index("export const AUTH_BASE_URL") :],
            encoding="utf-8",
        )
        substituir(
            src / "servicos/auth.js", "em src/servicos/firebase.js", "no arquivo .env"
        )
        (app / ".env.example").write_text(
            "EXPO_PUBLIC_FIREBASE_API_KEY=\nEXPO_PUBLIC_FIREBASE_PROJECT_ID=\nEXPO_PUBLIC_BACKEND_URL=https://backend-checker-news-1.onrender.com\n",
            encoding="utf-8",
        )
        with (app / ".gitignore").open("a", encoding="utf-8") as arquivo:
            arquivo.write("\n.env\n.env.*\n!.env.example\n")
        setup = app / "FIREBASE_SETUP.md"
        linha = next(
            l
            for l in setup.read_text(encoding="utf-8").splitlines()
            if l.startswith("4. Cole")
        )
        substituir(
            setup,
            linha,
            "4. Copie .env.example para .env e preencha os campos públicos apiKey e projectId do Firebase.",
        )
        (app / "README.md").write_text(
            """# Checker News

Siga [a configuração do Firebase](FIREBASE_SETUP.md). Execute `npm install` e `npx expo start --clear` nesta pasta.
O aplicativo compara fontes. A quantidade de matérias não comprova uma afirmação.
Para usar o servidor local, ajuste EXPO_PUBLIC_BACKEND_URL no .env. A chave GNEWS_KEY pertence apenas ao servidor.
""",
            encoding="utf-8",
        )
        app.rename(destino)
    print(f"Aplicativo preparado em {destino}")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destino", nargs="?", type=Path, default=RAIZ / "app")
    montar(parser.parse_args().destino.absolute())
