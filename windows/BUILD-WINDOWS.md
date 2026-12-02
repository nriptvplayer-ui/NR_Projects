# NR Max Tube — compilando para Windows

NR Max Tube é o PlasmaTube (Qt 6 + KDE Frameworks 6 + mpv) adaptado para Windows,
com nome, ícone e idioma pt-BR. O app depende de bibliotecas KDE, então o caminho
recomendado é o **KDE Craft** (o sistema oficial de build do KDE no Windows).

> Estas instruções NÃO foram executadas por quem preparou o projeto (o ambiente
> usado não tinha Windows/Qt/rede). Se algum passo falhar, copie o erro e peça ajuda.

## 1. Pré-requisitos
- Windows 10/11 64 bits
- Python 3.10+ e Git
- Visual Studio 2022 Build Tools (carga "Desenvolvimento para desktop com C++") — ou deixe o Craft usar MinGW
- ~30 GB livres e boa conexão (o Craft compila Qt e KDE Frameworks)

## 2. Instalar o Craft (PowerShell)
```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
iex ((Invoke-WebRequest https://raw.githubusercontent.com/KDE/craft/master/setup/install_craft.ps1 -UseBasicParsing).Content)
```
Siga o assistente (escolha o compilador instalado) e abra o "Craft" gerado.

## 3. Dependências do app
```powershell
craft --install-deps --option "kirigami-addons.enableTests=False" plasmatube
craft libs/mpv
craft libs/qt6/qtkeychain
```
(Se `plasmatube` não existir no seu Craft, instale: `kirigami`, `kirigami-addons`,
`ki18n`, `kconfig`, `kcoreaddons`, `purpose`, `mpvqt`, `qtkeychain`, `breeze-icons`.)

## 4. Compilar este código-fonte
```powershell
craft --configure --compile --install --src-dir C:\caminho\para\plasmatube-master plasmatube
```
ou manualmente, no shell do Craft:
```powershell
cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=C:\NRMaxTube
cmake --build build
cmake --install build
```
O executável será `NRMaxTube.exe`.

## 5. Empacotar
```powershell
craft --package plasmatube
```
Gera um instalador/ZIP com Qt, KDE e mpv incluídos. Coloque também o `yt-dlp.exe`
na mesma pasta do `NRMaxTube.exe` (https://github.com/yt-dlp/yt-dlp/releases).

## O que mudou em relação ao PlasmaTube
- Nome visível: **NR Max Tube**; executável `NRMaxTube.exe`; ícone novo (`windows/nrmaxtube.ico`)
- Tradução pt-BR (`po/pt_BR`, já 100% das strings do app) com a nova marca
- Sem D-Bus/MPRIS no Windows (recursos exclusivos do Linux), janela sem console
- Ícone da janela embutido no executável (não depende de tema do Linux)
- Código interno (classes, módulos QML) mantido igual para facilitar atualizações do upstream

Para regenerar o ícone: `python3 windows/make_icon.py windows` (requer Pillow).
