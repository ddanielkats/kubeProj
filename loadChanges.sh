docker build -t stapp:latest ./appshit/
kind load docker-image stapp:latest
helm upgrade my-release ./mychart
kubectl rollout restart deployment