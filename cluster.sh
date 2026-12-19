sudo systemctl start docker
docker build -t stapp:latest ./appshit/
kind delete cluster
kind create cluster --config=./cluster.yaml
sleep 5
kind load docker-image stapp:latest
#kind load docker-image postgres:16
helm install my-release ./mychart