### Выполнена разработка сервиса, база данных запускается через docker файлы. Чтобы запустить сервис в корне введите команду

docker compose up --build

Для демонстрации при запускае проверяется наличие в базе данных следующих сущностей.

Пользователи user_admin, user_manager, user_user, user_guest - у всех пароль "123". Каждому соответствующая роль создана и добавлена: admin, manager, user, guest.

Бизнес-элементы пользователи, товары, магазины, заказы. Заготовки для команд с бизнес-элементами размещен по url /api/business_element/{business_element_name}, ult business_element_name - наименование бизнес-элемента. В зависимости от вида запроса GET, POST, DELETE сделаны заготовки для чтения, редактирвоания, удаления. Редактированить доступы можно через таблицу базы данных access_roles_rules, где прописываются permissions для каждой role.

Проверить работу сервиса можно через swagger (localhost:8081/docs), либо Postman, ниже будет рассматриваться примеры тел запросов для swagger.

1) аутентификация через user_admin

/api/user/login

{
	"username" : "user_admin",
	"password" : "123"
}

в ответ получить acccess_token для использования его в дальнейших запросах

2) получение доступа к бизнес элементу users, на странице swagger нажав кнопку Authorize поставьте в поле значение из 1-ого шага acccess_token для прохождени авторизации. Запрос должен вернуть 200.

/api/business_element/users

3) аутентификация через user_manager

GET /api/user/login

{
	"username" : "user_manager",
	"password" : "123"
}

4) получение доступа к бизнес-элементу users, на странице swagger нажав кнопку Authorize поставьте в поле значение из 1-ого шага acccess_token для прохождени авторизации. Запрос должен вернуть 200.

GET /api/business_element/users

5) попытка получить доступ к бизнес-элементу shops, измените только url, запрос должен вернуть 403 ошибку.

GET /api/business_element/shops

6) аутентификация через user_user

/api/user/login

{
	"username" : "user_user",
	"password" : "123"
}

7) попытка доступа к бизнес-элементу goods, запрос должен вернуть 200.

GET /api/business_element/goods

8) попытка удаление у бизнес-элемента goods, запрос должен вернуть 403 ошибку.

DELETE /api/business_element/goods

Получается сделаны доступы для ролей, которые можно проверить:
- admin: users, goods, shops, orders - полный доступ ко всем бизнес-элементам и командам к ним,
- manager: users, goods, orders - только к этим бизнес-элементам и командам к ним,
- user: users, goods, orders - только чтение
- guest - нет никакого доступа.