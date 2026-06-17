/*
 * F1 25 Telemetry UDP Receiver (C++ Engine)
 *
 * Author: Daniel Flávio Brito Coelho
 * Institution: Federal University of Itajubá (UNIFEI)
 *
 * Description: Optimized headless UDP server for real-time telemetry
 * ingestion, packet routing, and benchmark metric extraction
 * (P99 Latency and Throughput) with disk logging.
 */

#include <iostream>
#include <cstring>
#include <sys/socket.h>
#include <netinet/in.h>
#include <unistd.h>
#include <chrono>
#include <fstream>
#include "f1_telemetry.h"

void print_banner() {
    std::cout << "=============================================\n";
    std::cout << "  F1 TELEMETRY BENCHMARK - ENGINE C++ NATIVO \n";
    std::cout << "=============================================\n";
}

int main() {
    print_banner();
    std::cout << "[INFO] Initializing network routines...\n";

    int sockfd;
    char buffer[2048];
    struct sockaddr_in servaddr, cliaddr;

    sockfd = socket(AF_INET, SOCK_DGRAM, 0);
    memset(&servaddr, 0, sizeof(servaddr));

    servaddr.sin_family = AF_INET;
    servaddr.sin_addr.s_addr = INADDR_ANY;
    servaddr.sin_port = htons(20777);

    if (bind(sockfd, (const struct sockaddr *)&servaddr, sizeof(servaddr)) < 0) {
        std::cerr << "[ERROR] Failed to bind to port 20777.\n";
        return -1;
    }

    std::cout << "[SUCCESS] UDP Socket opened successfully.\n";
    std::cout << "[INFO] Preparing log file...\n";

    std::ofstream csvFile("logs/benchmark_cpp.csv");
    csvFile << "timestamp_ns,packet_id,processing_time_ns\n";

    std::cout << "[INFO] Engine waiting for the first packet\n";

    socklen_t len = sizeof(cliaddr);

    bool isFirstPacket = true;
    struct timeval tv;
    tv.tv_sec = 2;
    tv.tv_usec = 0;

    while (true) {
        int n = recvfrom(sockfd, buffer, sizeof(buffer), 0, (struct sockaddr *)&cliaddr, &len);
        if (n < 0) {
            std::cout << "\n[SUCCESS] 🏁 Injection Finished!\n";
            std::cout << "[INFO] Flushing buffer and saving to disk...\n";
            break;
        }

        if (isFirstPacket) {
            setsockopt(sockfd, SOL_SOCKET, SO_RCVTIMEO, &tv, sizeof(tv));
            isFirstPacket = false;
            std::cout << "[INFO] ⚡ Injection detected! 2s timeout activated.\n";
        }

        auto start = std::chrono::high_resolution_clock::now();

        PacketHeader header;
        std::memcpy(&header, buffer, sizeof(PacketHeader));

        auto end = std::chrono::high_resolution_clock::now();
        auto duration = std::chrono::duration_cast<std::chrono::nanoseconds>(end - start).count();

        csvFile << std::chrono::duration_cast<std::chrono::nanoseconds>(start.time_since_epoch()).count() << ","
                << (int)header.m_packetId << "," << duration << "\n";
    }

    std::cout << "[INFO] Shutting down.\n";
    close(sockfd);
    return 0;
}