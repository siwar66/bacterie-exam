# Bactérie - Examen SI Critique 2026

## Outil de test de performance choisi
k6

## Architecture
- 4 pods Kubernetes (1 par état de la bactérie)
- Communication via gRPC
- Monitoring via Prometheus
- Page web pour les transitions

## États
- stable_vivant : état initial, volume = 1m³
- hypertrophie : +10% volume toutes les 10s
- atrophie : -5% volume toutes les 10s
- stable_impasse : volume figé