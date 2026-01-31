format:
	black server.py
	prettier -w ui/

dev:
	poetry run fastapi dev server.py

server:
	poetry run fastapi run server.py
