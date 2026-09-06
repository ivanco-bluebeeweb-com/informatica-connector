# Informatica Connector — Auth & Credentials Standard

**Compliance:** AUTH_AND_CREDENTIALS_STANDARD.md (B1–B10)

## Схема аутентификации
- **Метод:** Informatica Session Token via /server/federation/oauth/token
- **Хранение:** Секреты сохраняются изолированно в хранилище секретов платформы Imperal.
- **Валидация:** При сохранении ключа выполняется тестовый запрос `GET /saas/api/v2/runtimeEnv`.
- **Отключение:** Удаление локальных ключей без воздействия на аккаунт вендора.
