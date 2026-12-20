.PHONY: test api ui docker-build up bundle

test:
	pytest -v

api:
	uvicorn duramfg.api:app --reload --host 0.0.0.0 --port 8000

ui:
	streamlit run src/duramfg/dashboard.py --server.port 8501

docker-build:
	docker build -t duramfg:0.3.0 .

up:
	docker compose up --build

bundle: test
	mkdir -p /tmp/duramfg-stage
	rm -rf /tmp/duramfg-stage/duramfg
	mkdir -p /tmp/duramfg-stage/duramfg
	rsync -a \
		--exclude='.git' \
		--exclude='.pytest_cache' \
		--exclude='*.egg-info' \
		--exclude='__pycache__' \
		--exclude='*.pyc' \
		--exclude='.venv' \
		--exclude='dpp.json' \
		./ /tmp/duramfg-stage/duramfg/
	COPYFILE_DISABLE=1 tar -czf ~/Desktop/duramfg-v0.3.0.tar.gz -C /tmp/duramfg-stage duramfg
	ls -lh ~/Desktop/duramfg-v0.3.0.tar.gz
