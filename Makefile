run:
		@uvicorn workout_api.main:app --reload

create-migrations:
		@PYTHONPATH=$PYTHONPATH:$(pwd) alembic revision --autogenerate -m $(d)

run-migrations:
		@PYTHONPATH=$PYTHONPATH:$(pwd) alembic upgrade head
# para executar o nosso código, basta executar o comando: make run