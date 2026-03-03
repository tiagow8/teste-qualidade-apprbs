📊 Execução dos Testes

Resultado obtido na execução automatizada:

Total de testes: 16

Sucesso: 12

Falhas: 4

Tempo de execução: 2m21s

🔍 Principais falhas detectadas:

Interação com botão AVANÇAR inconsistente

Campo telefone não interagível

Estrutura dinâmica impactando automação

Elementos renderizados via JS sem sincronização adequada



🧪 Teste Técnico – Análise de Qualidade
Página: qualidade.apprbs.com.br/site

Candidato: Tiago Gomes
Ferramentas utilizadas: Python · Selenium · Pytest · Testes Manuais
Tipo de Teste: Funcional + Exploratório + Responsividade

🎯 Objetivo

Realizar análise funcional, estrutural e de usabilidade da página institucional SITE, considerando:

Versão Desktop

Versão Mobile

Fluxos principais

Validação de formulário

Conteúdo e consistência visual

🖥️ Análise – Versão Desktop
✅ Pontos Positivos

✔ Layout moderno e bem estruturado
✔ Hierarquia visual clara
✔ Call-to-actions bem posicionados
✔ Responsividade parcial funcional
✔ Estrutura sem erros críticos de carregamento
✔ Links principais renderizando corretamente

❌ Problemas Identificados
1️⃣ Conteúdo “Lorem Ipsum” em Produção

Tipo: Correção
Classificação: Usabilidade
Prioridade: 🔴 Alta

Onde ocorre:

Seção "Conheça nossos diferenciais"

Seção "Próximos eventos"

Depoimentos de alunos

Impacto:

Presença de texto fictício compromete:

Credibilidade institucional

SEO

Experiência do usuário

2️⃣ Validação de Formulário Pouco Clara

Tipo: Melhoria
Classificação: Usabilidade
Prioridade: 🟡 Média

O formulário da newsletter:

Exibe "Preencha este campo"

Não detalha formato esperado

Não indica claramente qual validação falhou

Impacto:

Pode gerar abandono do formulário.

3️⃣ Campo Telefone com Máscara Interferindo na Interação

Tipo: Correção
Classificação: Utilidade
Prioridade: 🔴 Alta

O campo telefone:

Utiliza máscara dinâmica com bandeira do país

Durante automação apresentou comportamento inconsistente

Pode causar falhas dependendo do navegador ou foco do input

Evidência técnica:

Testes automatizados identificaram:

ElementNotInteractableException

Dependência forte de JavaScript

Impacto:

Pode bloquear envio do formulário

Dificulta automação

Pode gerar inconsistência para usuários

4️⃣ Botão “Concluir” Permanece Desabilitado Sem Feedback Inicial

Tipo: Melhoria
Classificação: Usabilidade
Prioridade: 🟡 Média

O botão permanece desabilitado até preenchimento completo, porém:

Não há orientação prévia clara

Usuário descobre tentativa e erro

📱 Análise – Versão Mobile

Testes realizados via simulação mobile.

✅ Pontos Positivos

✔ Layout adapta corretamente
✔ Elementos empilhados corretamente
✔ Botões com tamanho adequado para toque
✔ Seção de eventos mantém estrutura

❌ Pontos de Melhoria
1️⃣ Excesso de Espaçamento Vertical

Em algumas seções:

Cards de diferenciais

Seção social

Pode gerar scroll excessivo.

2️⃣ Texto Lorem Ipsum também presente no Mobile

Mesmo problema estrutural do desktop.

3️⃣ Banner Principal perde destaque proporcional

No mobile:

Texto grande ocupa espaço excessivo

Call-to-action perde prioridade visual

Sugestão: Reduzir peso tipográfico em telas pequenas.

🔍 Testes Automatizados Implementados

Foram implementados testes com Selenium + Pytest para:

✔ Status HTTP

✔ Links não quebrados

✔ Tempo de carregamento

✔ Presença de botões

✔ Responsividade básica

✔ Validação de formulário

✔ Verificação de conteúdo indevido (Lorem Ipsum)

📊 Resultado Geral
Categoria	Status
Estrutura	✅ Boa
Performance	✅ Estável
Conteúdo	❌ Incompleto
Usabilidade	⚠ Pode melhorar
Mobile	✅ Funcional
Formulário	⚠ Necessita ajustes
📌 Conclusão Técnica

A página apresenta:

Boa base estrutural

Design consistente

Responsividade funcional

Porém, contém:

Conteúdo fictício em produção

Dependência excessiva de máscara JS

Feedback de validação pouco claro

Pequenos ajustes de UX necessários

Não foram identificadas falhas críticas de carregamento ou quebra estrutural.

🚀 Como Executar os Testes
pip install -r requirements.txt
pytest -v
📎 Observação Final

A análise combinou:

Teste manual exploratório

Inspeção visual desktop e mobile

Automação para validação funcional

🧪 Teste Técnico – Análise de Qualidade
Página: Certificação

🔗 https://qualidade.apprbs.com.br/certificacao

Candidato: Tiago Gomes
Tipo de Teste: Funcional + Exploratório + Responsivo
Ferramentas: Python · Selenium · Pytest

🎯 Objetivo

Realizar validação completa da página de Certificação considerando:

Estrutura visual

Conteúdo

Responsividade (Desktop e Mobile)

Funcionamento de botões

Fluxo do formulário

Experiência do usuário

Validação automatizada

🖥️ Análise – Desktop
✅ Pontos Positivos

✔ Layout moderno e bem estruturado
✔ Hierarquia visual clara
✔ CTA “Quero me certificar” bem destacado
✔ Imagens carregando corretamente
✔ Estrutura sem erros de renderização

❌ Problemas Identificados
1️⃣ Conteúdo Lorem Ipsum em Produção
Evidência:

Presença de múltiplos blocos com:

"Lorem Ipsum Text pellentesque..."

"Molestie semper mi lobortis..."

Impacto:

🔴 Alta prioridade

Compromete credibilidade institucional

Afeta SEO

Transmite sensação de ambiente não finalizado

2️⃣ Botão “Quero me certificar” – Fluxo Parcial

O botão direciona corretamente ao formulário, porém:

Não há microfeedback visual

Não há indicação de carregamento

Experiência depende totalmente do scroll

Prioridade: 🟡 Média

3️⃣ Formulário – Problemas Funcionais
Campo Telefone

Utiliza máscara com seleção de país

Automação identificou inconsistência de interação

Dependência forte de JavaScript

Erro identificado nos testes:

ElementNotInteractableException

Impacto:
🔴 Alta prioridade
Pode impedir avanço no fluxo dependendo do dispositivo/navegador.

Botão “Avançar”

Permanece desabilitado

Não informa claramente o motivo

Feedback de validação é genérico

Impacto:
🟡 Média prioridade
Pode gerar abandono do formulário.

📱 Análise – Mobile

Testes realizados via simulação mobile.

✅ Pontos Positivos

✔ Layout responsivo funcional
✔ Botões com tamanho adequado para toque
✔ Formulário adapta corretamente
✔ Elementos não quebram estruturalmente

❌ Problemas Mobile
1️⃣ Sobreposição Visual

Em algumas seções:

Texto grande sobreposto ao fundo

Hierarquia visual prejudicada

Impacto:
🟡 Média prioridade

2️⃣ Conteúdo Lorem Ipsum também presente no Mobile

Mesmo problema estrutural do Desktop.

Impacto:
🔴 Alta prioridade

3️⃣ Botão “Avançar” pouco visível

Cor com baixo contraste

Estado desabilitado não é intuitivo

Impacto:
🟡 Média prioridade

🤖 Testes Automatizados Implementados

Foram desenvolvidos testes com Selenium + Pytest para validar:

✔ Carregamento da página

✔ Presença de botões principais

✔ Funcionamento do CTA

✔ Fluxo do formulário

✔ Validação de campos obrigatórios

✔ Detecção de conteúdo indevido (Lorem Ipsum)

✔ Teste de interação com campo telefone

✔ Teste de responsividade básica

📊 Resultado Geral
Categoria	Status
Estrutura	✅ Estável
Responsividade	✅ Funcional
Conteúdo	❌ Incompleto
Botões	⚠ Parcial
Formulário	❌ Com falhas
UX	⚠ Pode melhorar
🔎 Conclusão Técnica

A página apresenta:

Base estrutural sólida

Design visual consistente

Responsividade funcional

Entretanto:

Contém conteúdo fictício em produção

Possui inconsistência no campo telefone

Fluxo do formulário não é totalmente confiável

Falta feedback claro ao usuário

Recomendação:

Remover todo conteúdo Lorem Ipsum

Revisar máscara do telefone

Melhorar feedback de validação

Implementar estados visuais mais claros nos botões

🚀 Como Executar os Testes
pip install -r requirements.txt
pytest -v
📌 Considerações Finais

A análise combinou:

Teste manual exploratório

Inspeção visual desktop e mobile

Testes automatizados para validação funcional

O foco foi identificar problemas reais de experiência, funcionalidade e confiabilidade do fluxo de certificação.
