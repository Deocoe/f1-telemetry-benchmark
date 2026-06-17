# 1: Compilação
FROM debian:bookworm-slim AS builder
RUN apt-get update && apt-get install -y g++ && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY . .
RUN g++ -O3 main.cpp -o backend_cpp

# 2: Execução Limpa
FROM debian:bookworm-slim
WORKDIR /app
COPY --from=builder /app/backend_cpp .
EXPOSE 20777/udp
CMD ["./backend_cpp"]