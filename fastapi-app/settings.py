TORTOISE_ORM = {
    'connections': {
        'default': {
            'engine': 'tortoise.backends.mysql',  # MySQL or Mariadb
            'credentials': {
                'host': '47.100.218.233',
                'port': '3306',
                'user': 'root',
                'password': '12345678',
                'database': 'fastapi_vue3',
                'minsize': 1,
                'maxsize': 10,
                'charset': 'utf8mb4',
                "echo": True
            }
        },
    },
    'apps': {
        'models': {
            'models': ["models"],
            'default_connection': 'default',
        }
    },
    'use_tz': True,
    'timezone': 'Asia/Shanghai'
}
