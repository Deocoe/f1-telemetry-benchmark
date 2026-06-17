# 1: Compilação
FROM eclipse-temurin:17-jdk AS builder
WORKDIR /app
COPY *.java ./
RUN javac *.java

# 2: Execução limpa
FROM eclipse-temurin:17-jre
WORKDIR /app
COPY --from=builder /app/*.class ./
EXPOSE 20777/udp
CMD ["java", "F1Receiver"]