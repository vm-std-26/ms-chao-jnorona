# ms-chao

Microservicio en Python de uso interno. Solo es accesible dentro del clúster mediante su Service `ms-chao`; no tiene
Route. Lo consume `ms-hola` con `CHAO_URL=http://ms-chao:8000`.

| Endpoint | Respuesta |
|---|---|
| `GET /chao` | `chao` |
| `GET /live` | `ok` |

## Configuración

| Variable | Obligatoria | Descripción |
|---|---|---|
| `PORT` | no | Puerto de escucha, inyectado desde `k8s/configmap.yaml`. Por defecto `8000`. |

## Prueba local

```
PORT=8001 python main.py
curl localhost:8001/live
curl localhost:8001/chao
```

Para probarlo junto con ms-hola, levante ms-hola con `CHAO_URL=http://localhost:8001`.

## Pipeline

Cada push a `main` ejecuta `.github/workflows/ci-cd.yml`:
1. `build`: construye la imagen y la publica en Docker Hub con el SHA del commit como tag.
2. `deploy`: inicia sesión en OpenShift, aplica `k8s/`, asigna la nueva imagen con `oc set image`, espera el rollout
   y muestra los endpoints del Service.

ms-chao se despliega antes que ms-hola.

## Verificación en el clúster

```
oc get svc ms-chao
oc get endpoints ms-chao
oc exec deploy/ms-hola -- python -c "import urllib.request; print(urllib.request.urlopen('http://ms-chao:8000/chao').read())"
```

## Secrets del repositorio

| Secret | Valor |
|---|---|
| `DOCKERHUB_USERNAME` | Usuario de Docker Hub |
| `DOCKERHUB_PAT` | Token de acceso de Docker Hub |
| `OPENSHIFT_SERVER` | URL de la API de OpenShift |
| `OPENSHIFT_TOKEN` | Token de larga duración de la ServiceAccount `github-deployer` |
| `OPENSHIFT_NAMESPACE` | Proyecto destino |

## Configuración inicial del clúster (una sola vez)

```
oc create sa github-deployer
oc policy add-role-to-user edit -z github-deployer
```

Nunca suba tokens al repositorio. Si uno se filtra, revóquelo y genere uno nuevo.
