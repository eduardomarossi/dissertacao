# dissertacao
Repositório com materiais desenvolvidos para dissertação de Eduardo Marossi

## Requisitos para uso das ferramentas

- Ferramenta Google XLS instalada com frontend C++ (necessário compilar da fonte, consulte no repositório da ferramenta)
- Sistema operacional Linux (testado apenas com Ubuntu 24.04 x64 LTS)
- Compilador C e C++ instalados no ambiente (recomenda-se instalar pacote build-essential)
- Python 3.9 ou superior instalado
- Altera Quartus Prime 2023

# Organização

- *Rede de Validação* contém a primeira versão da rede testada com sucesso e os resultados obtidos ao executar na FPGA Cyclone IV.

- *Biblioteca* contém a biblioteca e scripts desenvolvidos pelo autor para geração automática de arquivos C para compilação das redes parametrizadas, assim como criação de projeto no ambiente Altera Quartus e outras funcionalidades de teste. Deve se instalar a biblioteca atráves do pip localmente. Tipo de rede suportada pela biblioteca: multilayer Perceptron com suporte até 3 camadas intermediárias e número váriavel de neurônios, nas configurações binárias ou multiclasse (10 categorias). Associado ao dataset de teste MNIST.

- *Redes Estudadas* configurações das redes avaliadas na dissertação (dentro do arquivo config.py), junto com o arquivo de resultado obtido na simulação do conjunto de dados (17500 amostras no caso multiclasse) dentro do arquivo test_bench_results (simulado no ambiente Altera Questa).