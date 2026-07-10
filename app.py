from flask import Flask, render_template, request, jsonify
import grpc
import time
import bacterie_pb2
import bacterie_pb2_grpc

app = Flask(__name__)

# État initial de la bactérie
bacterie = {
    "volume": 1.0,
    "etat": "stable_vivant",
    "last_update": int(time.time())
}

# Adresses des pods gRPC
GRPC_HOSTS = {
    "stable_vivant": "stable-vivant-svc:50051",
    "hypertrophie": "hypertrophie-svc:50051",
    "atrophie": "atrophie-svc:50051",
    "stable_impasse": "stable-impasse-svc:50051"
}

def appeler_etat(etat, bacterie_data):
    host = GRPC_HOSTS[etat]
    channel = grpc.insecure_channel(host)
    stub = bacterie_pb2_grpc.BacterieServiceStub(channel)
    response = stub.Transition(bacterie_pb2.BacterieRequest(
        volume=bacterie_data["volume"],
        etat=bacterie_data["etat"],
        last_update=bacterie_data["last_update"]
    ))
    return response

@app.route('/')
def index():
    return render_template('index.html', bacterie=bacterie)

@app.route('/transition', methods=['POST'])
def transition():
    global bacterie
    nouvel_etat = request.form.get('etat')

    try:
        response = appeler_etat(nouvel_etat, bacterie)
        bacterie["volume"] = response.volume
        bacterie["etat"] = response.etat
        bacterie["last_update"] = response.last_update
    except Exception as e:
        print(f"Erreur gRPC: {e}")

    return jsonify({
        "volume": bacterie["volume"],
        "etat": bacterie["etat"],
        "etats_joignables": list(response.etats_joignables)
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)