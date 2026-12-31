# Ghost

![Tela inicial do Ghost](docs/images/ghost.png)

**We are Gears we are in everywhere .\`.**

by Denilson França · [github.com/Denilson-franca](https://github.com/Denilson-franca)

Ghost é um console de pentest para terminal. Ele reúne **mais de 210 ferramentas em 21 categorias** em uma única interface, do reconhecimento à pós-exploração: você busca, lê o que a ferramenta faz, instala e executa sem sair do terminal.

> **Uso autorizado.** Utilize somente em sistemas próprios ou com autorização por escrito.

## O que ele faz

- **Busca imediata:** digite na tela inicial e a lista filtra todas as ferramentas.
- **Ficha de cada ferramenta:** descrição, situação da instalação e ações de executar, instalar, abrir o repositório e desinstalar.
- **Descoberta com `/find`:** procura no catálogo e no GitHub a ferramenta certa para uma tarefa. Só sugere, não instala nada.
- **Planejamento com `/goal`:** transforma um objetivo em passos com comandos reais e pede a sua aprovação antes de cada um. Requer um modelo de IA configurado.
- **Execução em segundo plano:** roda varreduras longas em painéis do tmux.
- **Modo sem interface:** executa pipelines por linha de comando, consolida os achados em `findings.json` e gera relatório em Markdown.

`/find`, `/goal` e os painéis tmux ficam no modo `--classic`.

![Busca e ficha de uma ferramenta no Ghost](docs/images/ghost-demo.gif)

## Categorias

| Categoria | Ferramentas | Exemplos |
| - | - | - |
| Anonymously Hiding | 5 | Tor, proxychains-ng, Multitor |
| Information Gathering | 26 | nmap, Amass, Subfinder, theHarvester |
| Wordlist Generator | 8 | Cupp, crunch, CeWL, SecLists |
| Wireless Attack | 17 | aircrack-ng, Wifite, Bettercap, Kismet |
| SQL Injection | 7 | sqlmap, NoSQLMap, Ghauri |
| Phishing Attack | 13 | GoPhish, Evilginx3, dnstwist |
| Web Attack | 23 | Nuclei, ffuf, OWASP ZAP, WPScan |
| Post Exploitation | 15 | PEASS-ng, Sliver, Ligolo-ng, Evil-WinRM |
| Forensics | 12 | Volatility 3, Autopsy, Wireshark, Binwalk |
| Payload Creation | 6 | msfvenom, TheFatRat, Venom |
| Exploit Framework | 6 | Metasploit, RouterSploit, SearchSploit |
| Reverse Engineering | 10 | Ghidra, Radare2, JADX, GDB |
| DDOS Attack | 7 | hping3, slowhttptest, SlowLoris |
| Remote Admin (RAT) | 4 | Villain, Merlin, Covenant |
| XSS Attack | 6 | DalFox, kxss |
| Steganography | 10 | Steghide, zsteg, Stegseek |
| Active Directory | 10 | BloodHound, NetExec, Impacket, Certipy |
| Cloud Security | 7 | Prowler, ScoutSuite, Pacu, Trivy |
| Mobile Security | 6 | MobSF, Frida, Objection |
| Password / Hash Cracking | 7 | hashcat, John the Ripper, Hydra |
| Other Tools | 10 | Sherlock, Gospider, CyberChef |

Algumas entradas são referências, como laboratórios e guias, que o Ghost abre em vez de instalar. A relação completa está na [lista de ferramentas](docs/TOOLS.md).

## Instalação

Requer Python 3.10 ou superior e `git`, em Linux ou macOS. No Kali:

```bash
git clone https://github.com/Denilson-franca/ghost.git
cd ghost
sudo pip3 install . --break-system-packages
hackingtool
```

Para atualizar uma instalação existente, dentro da pasta `ghost`:

```bash
git pull
sudo pip3 install . --break-system-packages --no-deps --force-reinstall
```

## Uso

| Comando | O que faz |
| - | - |
| `hackingtool` | abre a interface |
| `hackingtool --classic` | abre o modo texto, com `/find`, `/goal` e painéis tmux |
| `hackingtool --engagement acme --targets example.com --pipeline recon` | roda o pipeline de reconhecimento sem interface |
| `hackingtool --engagement acme --report` | gera o relatório em Markdown |

Na interface, digite para buscar, use `↑` `↓` para mover, `Enter` para abrir, `Esc` para voltar e `/` para ver os comandos.

O banner completo aparece em terminais com pelo menos 80 colunas por 30 linhas. Em janelas menores, o Ghost reduz o cabeçalho e continua funcionando.

O passo a passo de cada recurso está no [guia de uso](docs/HOW-TO-USE.md).

---

<sub>Construído sobre o hackingtool (open source, [MIT](LICENSE)) de Z4nzu; visual e ajustes por Denilson França.</sub>
