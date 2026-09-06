# Informatica Connector — Connector Discovery

**Official Documentation:** https://informatica.com  
**Base URL:** https://<pod>.informaticacloud.com/saas/api/v2  
**Auth Model:** Informatica Session Token via /server/federation/oauth/token  

## Основные сущности вендора
- задачи интеграции (/task), агенты выполнения (/runtimeEnv), статусы активности (/activityLog)

## Лимиты и особенности API
- Соблюдение Rate Limits вендора, обработка HTTP 429 с экспоненциальным backoff.
- Валидация входных данных по Pydantic-схемам вендора до отправки запроса.
- Тестовая точка проверки подключения: `GET /saas/api/v2/runtimeEnv`.
