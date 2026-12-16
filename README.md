# ms-hola

Microservicio en Python (librería estándar) que llama a [ms-chao](https://github.com/landetaedwin/ms-chao-landetaedwin) y devuelve su respuesta. Se expone a internet con una Route de OpenShift.

| Endpoint | Respuesta |
|---|---|
| `GET /hola` | `hola -> chao` (502 si `ms-chao` no responde) |
| `GET /live` | `ok` |

La dirección de `ms-chao` se lee de la variable `CHAO_URL`. En OpenShift llega desde `k8s/configmap.yaml`.

## Ejecutar en local

Con `ms-chao` corriendo en el puerto 8001:

```bash
CHAO_URL=http://localhost:8001 python main.py
curl http://localhost:8000/hola
```

## CI/CD

Cada push a `main` ejecuta `.github/workflows/ci-cd.yml`:

1. **build**: construye la imagen y la publica en Docker Hub como `landetaedwin/ms-hola:<SHA del commit>`.
2. **deploy**: reemplaza `__IMAGE_TAG__` por ese SHA y aplica `k8s/` en OpenShift.

Secrets necesarios: `DOCKERHUB_PAT`, `OPENSHIFT_SERVER`, `OPENSHIFT_TOKEN` y `OPENSHIFT_NAMESPACE`.
