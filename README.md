# Ghost

```text
  ______   __    __   ______    _______  ________
 /######\ |##|  |##| /######\  /#######||########|
|##|‾‾‾‾  |##|  |##||##|‾‾|##||##|‾‾‾‾‾  ‾‾|##|‾‾
|##| ____ |##|__|##||##|  |##||##|____     |##|
|##||####||########||##|  |##| \######\    |##|
|##| ‾|##||##|‾‾|##||##|  |##|  ‾‾‾‾|##|   |##|
|##|__|##||##|  |##||##|__|##| _____|##|   |##|
 \######/ |##|  |##| \######/ |#######/    |##|
  ‾‾‾‾‾‾   ‾‾    ‾‾   ‾‾‾‾‾‾   ‾‾‾‾‾‾‾      ‾‾
```

**We are Gears we are in everywhere .`.**

by Denilson França · [github.com/Denilson-franca](https://github.com/Denilson-franca)

Console de pentest para terminal: 219 ferramentas em 21 categorias, com busca,
instalação e execução em um só lugar.

> Use somente em sistemas próprios ou com autorização por escrito.

## Instalação

Requer Python 3.10 ou superior em Linux ou macOS.

```bash
git clone https://github.com/Denilson-franca/ghost.git
cd ghost
sudo pip3 install . --break-system-packages --no-deps --force-reinstall
hackingtool
```

Em uma máquina nova, rode o `pip3 install` sem `--no-deps` na primeira vez, para
instalar as dependências.

## Uso

| Comando | O que faz |
|---|---|
| `hackingtool` | abre a interface: digite para buscar, setas para mover, Enter para abrir |
| `hackingtool --classic` | abre o modo texto, com `/find`, `/goal` e painéis tmux |

- [Guia de uso](docs/HOW-TO-USE.md)
- [Lista de ferramentas](docs/TOOLS.md)

## Créditos

Baseado no hackingtool, © 2020 Mr.Z4nzu, licença MIT. Texto completo em [LICENSE](LICENSE).
