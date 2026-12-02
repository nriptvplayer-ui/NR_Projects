# Compilar o NR Max Tube no GitHub (sem usar seu disco)

1. Crie conta em https://github.com e clique em **New repository** (nome: `nrmaxtube`, pode ser *Private*).
2. Descompacte `NRMaxTube-windows-source.zip` e envie o conteúdo da pasta `plasmatube-master`
   para o repositório (botão **Add file > Upload files**; arraste os arquivos e pastas,
   inclusive a pasta oculta `.github`). Se o upload pelo site não aceitar pastas ocultas,
   use o GitHub Desktop.
3. Abra a aba **Actions** > **Build NR Max Tube (Windows)** > **Run workflow**.
4. Aguarde (primeira vez: várias horas). Ao terminar, abra a execução e baixe
   o arquivo em **Artifacts > NRMaxTube-windows**.
5. Se falhar (vermelho), abra o passo que falhou, copie as últimas ~40 linhas do log
   e envie ao Claude para ajustar o fluxo. É normal precisar de 1–3 tentativas.

Observação: repositórios privados têm cota mensal de minutos grátis; públicos não têm limite.
