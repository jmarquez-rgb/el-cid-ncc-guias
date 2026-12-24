[← Anterior: Construir su tablero](01-construir-su-tablero.md) · [Siguiente: Widgets y dashboards de NCC →](../06-control-del-marcador/01-widgets-y-dashboards-de-ncc.md)

# Dónde hospedar el tablero y el WFM (y cómo hacerlo seguro)

El tablero y el WFM muestran datos operativos de El Cid (volúmenes, agentes, desempeño) y pueden incluir datos personales de socios. **Hospédelos donde solo entren personas autorizadas.**

## Lo primero: no use hospedaje público para datos reales

GitHub Pages es útil para documentación y demos, pero el sitio publicado es **público** en las cuentas estándar (solo ciertos planes empresariales permiten restringir el acceso). Aunque el repositorio sea privado, **cualquiera con la URL** podría ver la página y su `data.json`.

- Para documentación (esta guía) o un tablero con **datos de demostración**: GitHub Pages es adecuado.
- Para datos reales de operación: use una de las opciones de abajo con inicio de sesión corporativo.

## Opciones de hospedaje

Elija según la nube y las herramientas que El Cid ya use. Todas permiten el mismo patrón: **sitio estático + trabajo programado + autenticación corporativa**.

| Opción | Cómo se ve | Autenticación |
|---|---|---|
| **Azure**: Static Web Apps (o App Service) + Functions programadas | Sitio estático y tarea que genera `data.json` | Microsoft Entra ID (inicio de sesión corporativo) |
| **AWS**: S3 + CloudFront + Lambda programada (EventBridge) | Sitio en bucket privado detrás de CDN | Cognito/IAM Identity Center, o autenticación OIDC en balanceador |
| **Google Cloud**: Cloud Run o Cloud Storage + Cloud Scheduler | Servicio con la página y la tarea | Identity-Aware Proxy (IAP) |
| **Servidor propio / VM interna** | Nginx + tarea `cron` o systemd | VPN o proxy inverso con SSO (OIDC/SAML) |
| **Cualquier sitio detrás de un proxy de acceso** (por ejemplo, Cloudflare Access, Tailscale) | Sitio estático en cualquier hosting | Proxy de identidad delante del sitio |

Criterios para decidir: ¿ya tienen SSO (Entra, Google, Okta)?, ¿dónde vive su equipo de TI?, ¿quién operará el trabajo programado?, ¿hay requisito de que los datos permanezcan en cierta región?

## Reglas de seguridad

1. **El token de NCC vive solo en el servidor** (gestor de secretos: Key Vault, Secrets Manager, Secret Manager, Vault). Nunca en el JavaScript del navegador, en el repositorio ni en archivos `.env` versionados.
2. **Mínimo privilegio.** Cree el Security Token con un perfil que solo lea lo necesario ([guía](../00-empezar/02-autenticacion.md)). Un perfil administrador da más acceso del necesario.
3. **Rotación.** Un Security Token dura ~180 días. Programe recordatorio y rote antes del vencimiento; un token vencido responde `403`.
4. **Publique agregados, no registros.** `data.json` debe tener totales por intervalo, cola o agente; no teléfonos, nombres de socios ni transcripciones.
5. **Autenticación en el sitio.** Todo acceso con inicio de sesión corporativo y, si es posible, autenticación multifactor. Defina quién ve qué (por ejemplo, un supervisor ve su equipo).
6. **HTTPS siempre**, y cabeceras de seguridad (`Content-Security-Policy`, `X-Content-Type-Options`, `Referrer-Policy`). No permita que otros sitios incrusten su tablero salvo que lo decidan.
7. **Grabaciones y transcripciones:** las URL de grabación vencen a los ~30 minutos. No las guarde ni las exponga; si necesita reproducirlas, pida la URL en el momento a través de su servidor y verifique el permiso del usuario.
8. **Registros de acceso (logs)** y alertas de fallo del trabajo programado (si falla, el tablero seguirá mostrando datos viejos: muestre la hora de actualización).
9. **Segregue ambientes**: pruebas con datos de muestra; producción con acceso restringido.
10. **Protección de datos personales:** revisen con su área legal y de cumplimiento las obligaciones aplicables a datos de socios (por ejemplo, retención y avisos de privacidad) y las reglas de consentimiento de grabación.

## Si usan GitHub Actions como tarea programada

Es una opción válida para generar `data.json`, siempre que:

- El token de NCC esté en **GitHub Secrets** (nunca en el código).
- El resultado se **despliegue a su hospedaje protegido** (no a un Pages público si hay datos reales).
- La cuenta de la organización tenga MFA y acceso mínimo al repositorio.

Plantilla: `ejemplos/tablero/refrescar-ejemplo.yml`.

## Lista de revisión antes de publicar

- [ ] Token en gestor de secretos; no aparece en el código ni en el historial de git.
- [ ] Sitio con inicio de sesión corporativo.
- [ ] `data.json` sin datos personales.
- [ ] HTTPS y cabeceras de seguridad.
- [ ] Alerta si el trabajo programado falla.
- [ ] Rotación del token programada.
- [ ] Revisión de legal/cumplimiento hecha.

[← Anterior: Construir su tablero](01-construir-su-tablero.md) · [Siguiente: Widgets y dashboards de NCC →](../06-control-del-marcador/01-widgets-y-dashboards-de-ncc.md)
