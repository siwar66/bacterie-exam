import grpc
from concurrent import futures
import time
import bacterie_pb2
import bacterie_pb2_grpc
from prometheus_client import start_http_server, Counter

# Métrique Prometheus
transitions_counter = Counter('atrophie_transitions_total',
                               'Nombre de transitions par atrophie')

class AtrophieServicer(bacterie_pb2_grpc.BacterieServiceServicer):
    def Transition(self, request, context):
        transitions_counter.inc()
        
        volume = request.volume
        now = int(time.time())
        last_update = request.last_update

        # -5% si 10 secondes écoulées
        if now - last_update >= 10:
            volume = volume * 0.95
            last_update = now
            print(f"Atrophie - Nouveau volume: {volume}")
        else:
            print(f"Atrophie - Pas encore 10s, volume: {volume}")

        # États joignables selon le volume
        if volume <= 0:
            etats_joignables = ["stable_vivant", "stable_impasse"]
        else:
            etats_joignables = ["stable_vivant"]

        return bacterie_pb2.BacterieResponse(
            volume=volume,
            etat="atrophie",
            etats_joignables=etats_joignables,
            last_update=last_update
        )

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    bacterie_pb2_grpc.add_BacterieServiceServicer_to_server(
        AtrophieServicer(), server
    )
    server.add_insecure_port('[::]:50051')
    server.start()
    print("Atrophie démarré sur port 50051")

    start_http_server(8001)
    print("Métriques Prometheus sur port 8001")

    server.wait_for_termination()

if __name__ == '__main__':
    serve()