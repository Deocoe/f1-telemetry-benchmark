# 🏎️ F1 25 Telemetry Benchmark (C++ vs Java in Cloud)

*🌐 [Read in English](README.md)*

![C++](https://img.shields.io/badge/C++-00599C?style=for-the-badge&logo=c%2B%2B&logoColor=white)
![Java](https://img.shields.io/badge/Java-ED8B00?style=for-the-badge&logo=java&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Python](https://img.shields.io/badge/Python-14354C?style=for-the-badge&logo=python&logoColor=white)

Um ambiente de testes em rede e servidor UDP construído para processar a telemetria do simulador **F125 (EA Sports)** sob condições extremas de estresse.


Este projeto foi desenvolvido como um benchmark de latência para a disciplina de Computação em Nuvem na Universidade Federal de Itajubá (UNIFEI). O estudo compara o processamento bruto de pacotes UDP (Little Endian) sob **saturação de rede** - utilizando a injeção massiva de um dataset pré-gravado, em vez da restrição nativa de 60Hz do jogo - entre uma linguagem compilada nativamente (**C++**) e uma baseada em máquina virtual gerenciada (**Java**).

---

## 🎯 Objetivo Arquitetural

Em sistemas de tempo real críticos na nuvem, a variação de atraso (Jitter) e a latência de cauda são imperdoáveis. O objetivo deste motor *headless* é isolar a camada de rede e provar o impacto do **Garbage Collector** da JVM frente ao gerenciamento manual de memória do C++ no processamento de milhares de pacotes UDP por segundo.

---

## ⚙️ Arquitetura do Projeto

O ecossistema é dividido em três microsserviços interativos conteinerizados:

1. **Python Injector:** Atua como um canhão de rede, lendo um *dataset* de telemetria binária gravado e saturando a porta UDP local em velocidade máxima.
2. **Motor C++:** Desenvolvido utilizando `sys/socket.h` e mapeamento direto de memória (`#pragma pack`) para deserialização de *structs* em complexidade O(1).
3. **Motor Java:** Desenvolvido utilizando a API de Sockets nativa do Java com extração Zero-Allocation O(1) dos bytes brutos, evitando acionamentos desnecessários do Garbage Collector.

Para fins de consulta e validação do mapeamento de memória dos pacotes UDP (Little Endian), a especificação técnica oficial da EA Sports (*Data Output from F1® 25*) foi incluída neste repositório. O documento completo está disponível na pasta `docs/`.

---

## 🧪 Metodologia e Boas Práticas de Benchmark
> 💡 **Nota sobre a Integridade dos Testes:**
> Para garantir a máxima precisão na coleta da latência e evitar flutuações irreais causadas por *Thermal Throttling* ou concorrência de CPU, certifique-se de fechar aplicações pesadas em segundo plano durante os testes.
>
> Além disso, **aguarde cerca de 10 segundos entre a execução de cada motor**. Isso garante que o sistema operacional libere completamente os buffers de rede e evite que a porta UDP fique retida no estado `TIME_WAIT`.

---

## 🚀 Como Replicar o Benchmark

### Pré-requisitos
* **Docker** e **Docker Compose** instalados.

### Passo 0: Gravação do Dataset (Opcional)
O repositório já acompanha um arquivo `telemetry_data.bin` com dados reais de uma sessão para testes imediatos. No entanto, se desejar gravar a sua própria telemetria direto do simulador:
1. Configure o F1 25 para enviar os pacotes UDP para `127.0.0.1:20777`.
2. Execute o script de gravação através do container python-tools:
   ```bash
   docker-compose run --rm python-tools python python/recorder.py
   ```

### Passo 1: Testar o Motor em C++
Para garantir a integridade das métricas e evitar conflito de portas de rede e concorrência de recursos, os motores devem ser testados **um por vez**.
1. Em um terminal, inicie o backend em C++:
```bash
docker-compose up --build backend-cpp
```
2. Em um segundo terminal, dispare o script de injeção do dataset:
```bash
docker-compose run --rm python-tools python python/injector.py
```
3. Quando a injeção terminar, o motor irá se encerrar automaticamente, então limpe o container com:
```bash
docker-compose down
```

### Passo 2: Testar o Motor em Java
Repita exatamente o mesmo ciclo do Passo 1, mas agora direcionando a carga para a JVM.
1. Em um terminal, inicie o backend em Java:
```bash
docker-compose up --build backend-java
```

2. Em um segundo terminal, dispare o script de injeção do dataset:
```bash
docker-compose run --rm python-tools python python/injector.py
```
3. Aguarde o encerramento automático do backend e limpe a rede com:
```bash
docker-compose down
```


### Passo 3: Análise de Dados
Com ambos os motores testados separadamente, os arquivos ``.csv`` estarão prontos na pasta ``logs/``. Para consolidar os dados, gerar a tabela de métricas no terminal e renderizar o gráfico comparativo, execute:
```bash
docker-compose run --rm python-tools python python/analyzer.py
```
O gráfico final será salvo como ``benchmark_result.png`` na raiz do seu projeto.

## 📊 Resultado e Conclusão
Ambas as linguagens são capazes de sustentar o throughput de 60Hz exigido pelo simulador. Contudo, em uma arquitetura Cloud escalável:
* O C++ apresenta determinismo absoluto. O Percentil 99 (P99) da latência é linear e próximo ao zero, garantindo previsibilidade de CPU e economia de recursos nas instâncias provisionadas.
* O Java apresenta uma "cauda longa" de latência gerada por Jitter. Os picos de interrupção evidenciam as pausas de rede causadas pelo Garbage Collector e pelo JIT.

## 🔮 Próximo Passo
Este repositório serve como um estudo fundacional de viabilidade técnica. O objetivo de documentar a latência extrema destas duas linguagens não foi apenas um exercício acadêmico, mas a etapa de validação de requisitos não-funcionais para futuros sistemas.

Com os resultados do benchmark comprovando a superioridade, estabilidade e o determinismo do sistema em C++, o próximo passo deste projeto é evoluir o motor para a construção de uma aplicação visual:

- [ ] **Timing Tower (Torre de Cronometragem Ao Vivo):** O objetivo é replicar o painel oficial de transmissão da F1. A meta é exibir o *Delta Time* (Interval/Leader), compostos de pneus, punições e status de todos os carros em um dashboard com precisão de milissegundos.