<div align="center">

# Assets Default

**1.600 exemplos interativos em um único HTML para usar offline.**

[Baixar a biblioteca](https://github.com/Typokt/Assets_Default/raw/refs/heads/main/index.html) · [Exportação](#exportação) · [English](../README.md)

</div>

![Biblioteca em português com o resultado Botões na busca de Atalhos](images/atalhos.png)

## Primeiros passos

1. Baixe o [index.html](https://github.com/Typokt/Assets_Default/raw/refs/heads/main/index.html) e abra o arquivo salvo no Chrome ou Edge. Se aparecer o código no GitHub, clique em **Download raw file**.
2. Use o seletor no canto superior direito para escolher português, inglês, espanhol, francês ou alemão. A interface, os nomes e as descrições acompanham o idioma. Os exemplos preservam seus textos originais.
3. Pressione **Alt + K**, digite `botão` e confirme com **Enter**. A busca de Atalhos encontra os sete tipos e as 42 categorias. Use as setas para escolher entre os resultados.
4. Para encontrar uma peça pelo nome, pressione **Ctrl + K** ou **/** e procure `Disco de órbitas`. Passe o mouse sobre o cartão para animá-lo ou toque nele para abrir a prévia.
5. Experimente as cores, ajuste o efeito e escolha o tamanho de exportação. Para comparar duas peças, use **Comparar** e selecione os dois cartões.

## O acervo

| Tipo | Quantidade |
| --- | ---: |
| Motion | 657 |
| Componentes | 637 |
| Blocos e seções | 143 |
| Telas | 79 |
| Ilustrações | 55 |
| Templates | 28 |
| Ferramentas | 1 |

Além dos 1.600 itens, 53 oferecem uma variante **Clean**. Use **←** e **→** para navegar entre as fichas. **Esc** fecha o menu ativo, sai da tela cheia ou fecha a ficha.

![Prévia do Disco de órbitas em tema escuro com controles de aparência e exportação](images/preview.png)

### Rostos ilustrados

![Seis retratos vetoriais originais](images/portraits.svg)

Em **Ilustrações**, procure `Rostos ilustrados`. Use as setas ou deslize para ver os seis retratos originais. Digite um nome para gerar um rosto e clique em **Salvar SVG**. Deixe o campo vazio para salvar o retrato em exibição. O mesmo nome gera o mesmo desenho. O processamento é local e o arquivo vetorial não inclui o nome.

## Exportação

- **Copiar HTML** e **Baixar HTML** preservam as interações e a aparência escolhida.
- **Incorporar** oferece um trecho responsivo para páginas que aceitam scripts e iframes.
- **Baixar PNG** salva um quadro. Pause o movimento antes de baixar para escolher o instante.
- **TSX** e **SVG** aparecem nos exemplos compatíveis.
- **Favoritos → Baixar seleção** gera um ZIP com índice, exemplos e avisos de licença.

Escolha Full HD (1920 × 1080), QHD (2560 × 1440) ou 4K UHD (3840 × 2160). A composição mantém a proporção original e pode ter margens. A tela cheia usa a resolução disponível no monitor.

As miniaturas animadas por script têm meta de 24 FPS durante a interação e pausam em repouso. As prévias de motion e os exemplos HTML exportados têm meta de 60 FPS. A taxa efetiva varia com o equipamento, o navegador e a cena.

## Compartilhar com alguém

Envie apenas o `index.html` para compartilhar o acervo completo. Se o aplicativo de mensagens bloquear HTML, envie o arquivo em ZIP. Os favoritos, o histórico e as preferências ficam no navegador quando o armazenamento local está disponível.

Para integrar uma peça com um assistente de programação, anexe o **HTML exportado da peça** e informe o framework e as regras visuais do projeto. Uma sugestão de pedido é a seguinte.

> Integre o exemplo anexo à minha página. Preserve os tempos de animação, a interação com o ponteiro e a navegação por teclado. Use as cores do meu projeto e mantenha os créditos incluídos.

## Verificação e créditos

O catálogo usa dados de exemplo. Revise os formulários, as permissões e a acessibilidade ao integrar uma peça em produção. Para validar a estrutura, execute `python tools/catalog.py` com Python 3.10 ou posterior.

Consulte o [guia de contribuição](../CONTRIBUTING.md) e os [avisos de terceiros](THIRD_PARTY_NOTICES.txt).
