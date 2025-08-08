# API Example with FastAPI

# API Iris

This is an example how to use FastAPI to build a simple API REST. Use it as a template.

## Requirements

- Python 3.8+
- FastAPI
- Uvicorn

## Instalation

1. Clone the repository:
```bash
git clone <repo_url>
cd <repo_name>
```

2. Build an activate a virtual enviroment
```bash
python -m venv venv
source venv/bin/activate
```

3. Intall the dependencies
```bash
pip install -r requirements.txt
```

## Execution

To run the server use the following command:
```bash
uvicorn <file>:<app> --workers 4 --no-access-log
```

## Benchmark
To benchmark the implementation use:
```
wrk -t1 -c16 -d5s http://localhost:8000/fibonacci/10
```
