# Little Lemon capstone

Practice project from the Meta Back-End Developer certificate. A Django REST Framework API for a fictional restaurant's menu, with token login.

## Run it

You need Python 3.12.

```bash
git clone https://github.com/yousefmfawzy/Capstone-project.git
cd Capstone-project
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

It uses SQLite by default. For MySQL, install `mysqlclient` and set `DB_NAME`, `DB_USER` and
`DB_PASSWORD`.

## API

| Endpoint | Method | Who | Purpose |
|---|---|---|---|
| `/restaurant/index` | GET | everyone | Start page |
| `/restaurant/menu/` | GET, POST | logged in | List or add menu items |
| `/restaurant/menu/<id>` | GET, PUT, PATCH, DELETE | logged in | One menu item |
| `/api/menu-items/`, `/api/menu-items/<id>` | GET | everyone | A second menu list, from an earlier exercise |
| `/api/menu-items/` | POST | logged in | Add an item to it |
| `/api/menu-items/<id>` | DELETE | logged in | Delete an item from it |
| `/api/message/` | GET | logged in | Checks that the token works |
| `/auth/users/` | POST | everyone | Register |
| `/auth/token/login/` | POST | everyone | Get a token |

Send the token as `Authorization: Token <token>`.

## Tests

```bash
python manage.py test
```

They cover the menu list and who may change the menu.
