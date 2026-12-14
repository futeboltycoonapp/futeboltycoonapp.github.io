# Futebol Tycoon — Site Oficial

Site oficial do Futebol Tycoon, jogo de manager de futebol leve pra celular e PC.

**Download do APK direto no site, sem senha, 24/7.**

Feito por Muse IA da Meta — Otimizado com base no processador Snapdragon 680. Criador das ideias: Lucas NC — pra rodar leve no celular e no PC.

O desenvolvedor e a Muse IA não têm licença da FIFA PRO. Use por sua conta e risco.

## Processo de publicação de versão nova (não esquecer)

A cada versão nova do jogo, atualizar JUNTO no repositório do site:
1. `index.html` — boletim dev novo no topo (versão anterior perde o selo "Versão atual") e botões "Baixar APK vX.Y (NNN KB)".
2. `apk-data.js` — APK novo embutido em base64 (conferir roundtrip: decodificar e comparar com o APK entregue).
3. `painel.html` — versão/versionCode/nome, último boletim e rotas (continua não linkado, `noindex`, PIN só visual).
4. `versao.json` — `versao`, `versionCode`, `nome`, `download` e `atualizadoEm` da versão nova. É esse arquivo que o botão "Verificar atualização" do jogo (aba Clube, só ao tocar) consulta em https://futeboltycoonapp.github.io/versao.json — se ele ficar velho, o jogo não avisa da atualização.

## Datapacks (datapacks/)

CSVs do desenvolvedor + `datapacks.json` (manifesto) publicados em https://futeboltycoonapp.github.io/datapacks/ — é de lá que a gaveta 📦 Datapacks do jogo (v4.14+) baixa, e a seção Datapacks do `index.html` lista os mesmos arquivos. Ao trocar um datapack, atualizar CSV, manifesto (bytes/clubes/jogadores) e a lista no `index.html` juntos, mantendo os nomes de arquivo.

## Painel de atividades (painel.html)

Página de atalhos do Lucas (rotas, versão, links pro GitHub), publicada junto mas **não linkada** no site público e com `noindex`. GitHub Pages é estático, sem login de verdade: o PIN é trava visual guardada só no aparelho (primeira visita cria), não segurança real — por isso o painel não guarda nada sensível. Atividade real (publicações/visitas) é no GitHub logado: Actions e Insights/Traffic do repositório.

## Reportar bug

Seção `#reportar-bug` no `index.html`: bug crítico ou leve, link pro GitHub Issues do repositório, limite de 2 envios a cada 7 dias e o recado “Calma, seu caso está em análise. É só uma pessoa que administra tudo e uma IA.” Sem coletar dados pessoais, sem cookies/tracking.
