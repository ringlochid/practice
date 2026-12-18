# Practice

[Explore 22 live frontend demos](https://ringlochid.me/practice/)

This collection contains 27 projects.

| Directory | Projects |
| --- | --- |
| [frontend](frontend/) | 14 static exercises and 8 React apps |
| [backend](backend/) | Alembic, SQLAlchemy and Redis Streams |
| [algorithms](algorithms/) | LeetCode solutions |
| [machine-learning](machine-learning/) | PyTorch NLP experiments |

## Database exercises

Set `DATABASE_URL` in your shell to a PostgreSQL SQLAlchemy URL using the `postgresql+psycopg` driver. Use separate local databases for Alembic and SQL practice. For the SQL Docker Compose service, also export `POSTGRES_PASSWORD` and point the URL to the matching account on localhost, port 5432, database `orm_practice`. Keep credentials out of version control.

## Gallery

In a fresh checkout with Node 22 and Python 3, run `python showcase/build.py`, then `python -m http.server --bind 127.0.0.1 -d build`. Open [the local gallery](http://127.0.0.1:8000/practice/). The build expects an unused `build/practice` directory.

To add a demo, update the project list in [build.py](showcase/build.py), the gallery in [index.html](showcase/index.html) and its screenshot in `showcase/thumbs`. Set the app base to `/practice/<folder>/`. Push to main to rebuild GitHub Pages or run the workflow manually. Only the gallery and listed frontend apps are deployed.

Frontend challenges by [Frontend Mentor](https://www.frontendmentor.io/). Third-party assets retain their respective licenses.
