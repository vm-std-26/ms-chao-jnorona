###
```sh
wget https://mirror.openshift.com/pub/openshift-v4/clients/ocp/stable/openshift-client-linux.tar.gz

```
```sh 
tar -xvf openshift-client-linux.tar.gz
```

```sh 
sudo install -m 755 oc /usr/local/bin/oc
```

```sh 
oc version --client
```
```sh 
oc apply -f n yamls
```
```sh 
export K8S_NAMESPACE="vm-alumno-26"
envsubst '${K8S_NAMESPACE}' < k8s/configmap.yaml | microk8s kubectl apply -f -
```

```sh 
export K8S_NAMESPACE="tuusuario-dev"
export DOCKER_IMAGE="tu-usuario/tu-imagen:tag"
export DOCKER_PORT=8080

for file in k8s/*.yaml; do
  if [ "$(basename "$file")" != "namespace.yaml" ]; then
    envsubst '${K8S_NAMESPACE} ${DOCKER_IMAGE} ${DOCKER_PORT}' < "$file" | oc apply -f - -n "$K8S_NAMESPACE"
  fi
done
```
```sh 
oc expose service vm-alumno-26-service -n apps-register-dev
oc get route vm-alumno-26-service -n apps-register-dev
```
