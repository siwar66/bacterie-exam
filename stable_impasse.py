import grpc
from concurrent import futures
import time
import bacterie_pb2
import bacterie_pb2_grpc
from prometheus_client import start_http_server, Counter

# Métrique Prometheus
transitions_counter = Counter('stable_impasse_transitions_total',
                               'Nombre de transitions par stable impasse')

class StableImpasseServicer(bacterie_pb2_grpc.BacterieServiceServicer):
    def Transition(self, request, context):
        transitions_counter.inc()
        print(f"Stable Impasse - Volume figé: {request.volume}")

        return bacterie_pb2.BacterieResponse(
            volume=request.volume,
            etat="stable_impasse",
            etats_joignables=[],  # aucune transition possible !
            last_update=int(time.time())
        )

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    bacterie_pb2_grpc.add_BacterieServiceServicer_to_server(
        StableImpasseServicer(), server
    )
    server.add_insecure_port('[::]:50051')
    server.start()
    print("Stable Impasse démarré sur port 50051")

    start_http_server(8001)
    print("Métriques Prometheus sur port 8001")

    server.wait_for_termination()

if __name__ == '__main__':
    serve()