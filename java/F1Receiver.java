/*
 * F1 25 Telemetry UDP Receiver (Java Engine)
 *
 * Author: Daniel Flávio Brito Coelho
 * Institution: Federal University of Itajubá (UNIFEI)
 *
 * Description: Optimized headless UDP server for real-time telemetry
 * ingestion, utilizing Java NIO for low-latency processing and metric
 * extraction (P99 Latency and Throughput).
 */

import java.net.DatagramPacket;
import java.net.DatagramSocket;
import java.io.FileWriter;
import java.io.IOException;
import java.net.SocketTimeoutException;

public class F1Receiver {

 private static void printBanner(){
  System.out.println("=============================================");
  System.out.println("  F1 TELEMETRY BENCHMARK - ENGINE JAVA (JVM) ");
  System.out.println("=============================================");
 }

 public static void main(String[] args){
  printBanner();
  System.out.println("[INFO] Initializing network routines on the JVM...");

  int port = 20777;
  byte[] buffer = new byte[2048];

  try(DatagramSocket socket = new DatagramSocket(port);
      FileWriter csvWriter = new FileWriter("logs/benchmark_java.csv")){

   System.out.println("[SUCCESS] UDP Socket opened successfully.");
   System.out.println("[INFO] Preparing log file...");
   csvWriter.append("timestamp_ns,packet_id,processing_time_ns\n");

   System.out.println("[INFO] Engine waiting for packets in Headless mode...");

   DatagramPacket packet = new DatagramPacket(buffer, buffer.length);
   boolean isFirstPacket = true;

   while (true){
    try {
     socket.receive(packet);

     if(isFirstPacket){
      socket.setSoTimeout(2000);
      isFirstPacket = false;
      System.out.println("[INFO] ⚡ Injection detected! 2s timeout activated.");
     }

     long start = System.nanoTime();
     int packetId = F1TelemetryParser.extractPacketId(packet.getData());
     long duration = System.nanoTime() - start;

     csvWriter.append(start + "," + packetId + "," + duration + "\n");
    } catch (SocketTimeoutException e) {
       System.out.println("\n[SUCCESS] 🏁 Injection Finished!");
       System.out.println("[INFO] Flushing buffer and closing files...");
       break;
     }
   }
  } catch (IOException e){
   System.out.printf("[ERROR] Network layer or I/O failure.");
   e.printStackTrace();
  }
 }
}