# Informatica Connector — Preparation

**Category:** C35. Data Integration & ETL / Reverse ETL  
**Status:** Canonical App Preparation (APP_PREPARATION_STANDARD.md)  
**Target API:** https://<pod>.informaticacloud.com/saas/api/v2  

## 1. Паспорт приложения
- **Название:** Informatica Connector
- **Категория:** C35. Data Integration & ETL / Reverse ETL
- **Официальный сайт:** https://informatica.com
- **Модель доступа:** Informatica Session Token via /server/federation/oauth/token

## 2. Человеческая проблема
Когда Data Governance Manager сталкивается с задачей комплексная интеграция корпоративных данных в масштабе Enterprise с контролем политик безопасности и мастер-данных, ей приходится вручную переключаться между сервисами, что приводит к задержкам и потере контроля данных.

## 3. Пользователи и роли
- **Data Governance Manager:** операционная работа, контроль выполнения сценариев.
- **Администратор безопасности / ИТ:** управление правами, ротация ключей доступа.
- **Оператор Imperal Cloud:** автоматизация сценариев через безопасные протоколы ICNLI.

## 4. Первичный сценарий
`проверка доступности рантайм-агентов -> запуск интеграционной задачи -> выгрузка лога активности`.

## 5. Границы и безопасность
- Никаких синтетических шаблонов от других предметных областей.
- Использование только принципа Bring Your Own Credentials (BYOC).
- Маскирование секретов и аудит всех изменений.
