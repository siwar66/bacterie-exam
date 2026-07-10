import grpc
from concurrent import futures
import time
import bacterie_pb2
import bacterie_pb2_grpc
from prometheus_client import start_http_server, Counter

# Métrique Prometheus
transitions_counter = Counter('stable_vivant_transitions_total', 
                               'Nombre de transitions par stable vivant')

class StableVivantServicer(bacterie_pb2_grpc.BacterieServiceServicer):
    def Transition(self, request, context):
        transitions_counter.inc()
        print(f"Stable Vivant - Volume reçu: {request.volume}")
        
        return bacterie_pb2.BacterieResponse(
            volume=request.volume,
            etat="stable_vivant",
            etats_joignables=["hypertrophie", "atrophie"],
            last_update=int(time.time())
        )

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    bacterie_pb2_grpc.add_BacterieServiceServicer_to_server(
        StableVivantServicer(), server
    )
    server.add_insecure_port('[::]:50051')
    server.start()
    print("Stable Vivant démarré sur port 50051")
    
    
    start_http_server(8001)
    print("Métriques Prometheus sur port 8001")
    
    server.wait_for_termination()

if __name__ == '__main__':
    serve()