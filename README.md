```bash
python -m venv venv
```
```bash
source venv/bin/activate
```
```bash
pip install -r requirements.txt
```

## Все тесты
```bash
pytest -v
```
## Конкретный файл
```bash
pytest tests/test_users.py -v
```

![Скриншот тестов](screenshot.png)