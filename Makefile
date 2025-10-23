run:
		@uvicorn workout_api.main:app --reload

create-migrations:
		@PYTHONPATH=$(pwd) /home/douglas/.pyenv/versions/venv/bin/alembic revision --autogenerate -m $(d)
# python -m alembic revision --autogenerate -m "$(d)"

run-migrations:
		@PYTHONPATH=$(pwd) /home/douglas/.pyenv/versions/venv/bin/alembic upgrade head
# python -m alembic upgrade head
# para executar o nosso código, basta executar o comando: make run