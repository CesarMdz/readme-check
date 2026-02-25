# readme-check

[![Python](https://img.shields.io/badge/python-3.9%2B-blue)](https://www.python.org/)
[![README Check](https://github.com/CesarMdz/readme-check/actions/workflows/readme-check.yml/badge.svg)](https://github.com/CesarMdz/readme-check/actions/workflows/readme-check.yml)

CLI pequeño para evaluar la calidad base de un `README` en proyectos open source.

## Qué valida

- Secciones clave: `Installation`, `Usage`, `Contributing`, `License`
- Presencia de badges al inicio del README
- Puntaje rápido de 0 a 100

Soporta encabezados en inglés y español (por ejemplo `Instalación`, `Uso`, `Licencia`).

## Instalación

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m ensurepip --upgrade
python -m pip install -e .
```

## Uso

```bash
readme-check .
```

Salida JSON:

```bash
readme-check . --format json
```

Modo estricto para CI (falla si el README no cumple):

```bash
readme-check . --strict --min-score 80
```

## Ejemplo de salida

```text
README: /path/to/README.md
Score: 80/100

Found sections:
- Installation
- Usage
- License

Missing sections:
- Contributing

Badges: yes
```

## Desarrollo

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

## Contributing

Contribuciones son bienvenidas. Abre un issue con contexto claro y luego un PR pequeño con tests.

## Licencia

MIT
