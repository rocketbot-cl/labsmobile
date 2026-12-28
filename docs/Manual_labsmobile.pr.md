



# Labsmobile
  
Módulo para enviar SMS via LabsMobile  

*Read this in other languages: [English](Manual_labsmobile.md), [Português](Manual_labsmobile.pr.md), [Español](Manual_labsmobile.es.md)*
  
![banner](imgs/banner-labsmobile.png)
## Como instalar este módulo
  
Para instalar o módulo no Rocketbot Studio, pode ser feito de duas formas:
1. Manual: __Baixe__ o arquivo .zip e descompacte-o na pasta módulos. O nome da pasta deve ser o mesmo do módulo e dentro dela devem ter os seguintes arquivos e pastas: \__init__.py, package.json, docs, example e libs. Se você tiver o aplicativo aberto, atualize seu navegador para poder usar o novo módulo.
2. Automático: Ao entrar no Rocketbot Studio na margem direita você encontrará a seção **Addons**, selecione **Install Mods**, procure o módulo desejado e aperte instalar.  


## Descrição do comando

### Enviar SMS
  
Para enviar um SMS você deve criar uma conta em https://www.labsmobile.com/
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|Usuário||user@test.com|
|Senha||*******|
|Número de Destino||56999999999|
|Mensagem||Esta é uma mensagem de teste|
|Tempo de espera opcional (segundos)|Tempo máximo de espera pela resposta do labsmobile, em segundos. Padrão 60 segundos.|60|
|Atribuir resultado à variável||Variável|
