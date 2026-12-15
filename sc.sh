kind delete cluster
kind create cluster --config=./cluster.yaml
sleep 5
kind load docker-image stapp:latest
helm install my-release ./mychart