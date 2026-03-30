SOURCES = {
    "users": {
        "type": "api",
        "url": "https://jsonplaceholder.typicode.com/users",
        "table": "users",
    },
    "posts": {
        "type": "api",
        "url": "https://jsonplaceholder.typicode.com/posts",
        "table": "posts",
    },
    "local_csv": {
        "type": "csv",
        "filepath": "data/users_export.csv",
        "table": "users_csv",
    },
}