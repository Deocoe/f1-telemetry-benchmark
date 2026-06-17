/*
 * F1 25 Telemetry UDP Parser - Data Extraction
 *
 * Author: Daniel Flávio Brito Coelho
 * Institution: Federal University of Itajubá (UNIFEI)
 *
 * Description: Utility class focused on the deserialization of binary packets
 * in Little Endian format, extracting headers and payloads according to the
 * official EA Sports specification.
 */

public class F1TelemetryParser {
    private static final int PACKET_ID_OFFSET = 5;

    public static int extractPacketId(byte[] data){
        return Byte.toUnsignedInt(data[PACKET_ID_OFFSET]);
    }
}