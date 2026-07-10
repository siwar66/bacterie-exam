import grpc
from concurrent import futures
import time
import bacterie_pb2
import bacterie_pb2_grpc
from prometheus_client import start_http_server, Counter

# Métrique Prometheus
transitions_counter = Counter('hypertrophie_transitions_total',
                               'Nombre de transitions par hypertrophie')

class HypertrophieServicer(bacterie_pb2_grpc.BacterieServiceServicer):
    def Transition(self, request, context):
        transitions_counter.inc()
        
        volume = request.volume
        now = int(time.time())
        last_update = request.last_update

        # +10% si 10 secondes écoulées
        if now - last_update >= 10:
            volume = volume * 1.10
            last_update = now
            print(f"Hypertrophie - Nouveau volume: {volume}")
        else:
            print(f"Hypertrophie - Pas encore 10s, volume: {volume}")

        return bacterie_pb2.BacterieResponse(
            volume=volume,
            etat="hypertrophie",
            etats_joignables=["stable_vivant"],
            last_update=last_update
        )

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    bacterie_pb2_grpc.add_BacterieServiceServicer_to_server(
        HypertrophieServicer(), server
    )
    server.add_insecure_port('[::]:50051')
    server.start()
    print("Hypertrophie démarré sur port 50051")

    start_http_server(8001)
    print("Métriques Prometheus sur port 8001")

    server.wait_for_termination()

if __name__ == '__main__':
    serve()