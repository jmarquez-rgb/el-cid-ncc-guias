[← Anterior: Conceptos](01-conceptos.md) · [Siguiente: Dónde está cada cosa →](03-donde-esta-cada-cosa.md)

# Autenticación y convenciones de la API

Referencia oficial de todos los endpoints: `https://api.thrio.com/`.

## Convenciones [VERIFICADO]

- Header: `authorization: <JWT>`. **Sin** el prefijo `Bearer`.
- Base: `https://<cluster>.thrio.io` (el `location` que devuelve el login).
- Fechas en **epoch milisegundos**.
- `403` = token inválido, vencido o sin permiso (*authority*); `409` = el objeto ya existe; `400` = parámetros inválidos o faltantes. `401` = credenciales inválidas.
- Algunos clientes HTTP (por ejemplo `urllib` de Python) son bloqueados por su User-Agent por defecto: fije uno propio.

## Opciones para obtener un token

| Opción | Vigencia | Uso recomendado |
|---|---|---|
| **Security Token** | ~180 días | Integraciones y servicios (WFM) |
| **Login Basic** (`token-with-authorities`) | ~16 h | Scripts y pruebas. No funciona con usuarios solo-SSO |
| **Token de la sesión del navegador** | Mientras dure la sesión | Pruebas puntuales |

### 1. Security Token (recomendado para servicios)

En NCC (como administrador): **Options Menu → Tenant → pestaña Security Tokens → +**.

1. **Name**: por ejemplo `wfm-elcid`.
2. **Type**: `Thrio` (no Salesforce).
3. **User profile**: el token hereda los permisos de ese perfil. Use el mínimo necesario (lectura de historial, reportes y grabaciones). **[CONFIRMAR]** el perfil mínimo en su tenant.
4. **Save** y copie el valor. Guárdelo en su gestor de secretos.

Programe la rotación antes de los ~180 días.

### 2. Login Basic

```bash
curl -s -u "$NCC_USER:$NCC_PASS" \
  https://login.thrio.com/provider/token-with-authorities
# -> { "token": "<JWT>", "location": "https://<cluster>.thrio.io", ... }
```

Use una cuenta de servicio dedicada. El token vence en ~16 h: renueve de forma automática.

### 3. Token del navegador

Con NCC abierto: DevTools → pestaña **Network** → cualquier request a `/data/api` → **Request Headers → authorization**. Lo anterior a `/data/api` en la URL es su cluster.

## Llamada de ejemplo

```bash
curl -s "$NCC_CLUSTER/analytics/api/v1/types/workitems/history?rows=5&start=0&rangeType=dateRange&rangeFrom=1778112000000&rangeTo=1778198400000" \
  -H "authorization: $NCC_TOKEN"
```

Un cliente de ejemplo con renovación de token está en `ejemplos/scripts/ncc_client.py`.

## Postman (opcional)

Variables de entorno `token` y `domain`. En el request de login (Basic), agregue en **Tests**:

```js
const j = pm.response.json();
pm.environment.set("token", j.token);
pm.environment.set("domain", j.location);
```

Y en los demás requests: header `authorization: {{token}}` y URL `{{domain}}/...`.

## Errores

| Síntoma | Causa | Acción |
|---|---|---|
| 401 `T_BAD_CREDENTIALS` | Contraseña errónea o cuenta SSO | No reintente en bucle (bloqueo de cuenta). Use Security Token |
| 401 con token nuevo | Prefijo `Bearer` | Quítelo |
| 403 | Token vencido o perfil sin permiso | Renueve o ajuste el perfil |

[← Anterior: Conceptos](01-conceptos.md) · [Siguiente: Dónde está cada cosa →](03-donde-esta-cada-cosa.md)
