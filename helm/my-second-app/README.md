Tu chart es simple-app-2 y tiene el puerto en values.yaml → service.port: 80, usado en templates/service.yaml:9.

Cambio imperativo con --set

helm upgrade my-second-app /home/brandon/documents/k8s-cka/helm/my-second-app \
  --set service.port=8080

Eso crea la revisión 2 del release (my-second-app está hoy en revision 1) sin tocar el values.yaml en disco.

Verificación:

helm list                                    # REVISION debe pasar a 2
helm history my-second-app                   # historial de revisiones
helm get values my-second-app                # muestra: service.port: 8080
kubectl get svc my-second-app-saludo         # PORT(S) 8080/TCP

Variantes útiles para el examen

# Varios valores a la vez
helm upgrade my-second-app ./ --set service.port=8080,replicaCount=3

# Forzar string (útil con tags tipo "2-alpine")
helm upgrade my-second-app ./ --set-string image.tag=2-alpine

# Instalar si no existe, upgrade si ya existe (idempotente)
helm upgrade --install my-second-app ./ --set service.port=8080

# Ver el YAML resultante ANTES de aplicar
helm upgrade my-second-app ./ --set service.port=8080 --dry-run --debug

# Volver atrás
helm rollback my-second-app 1