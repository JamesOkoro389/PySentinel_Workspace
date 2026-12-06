# PySentinel — Configurable System Health Monitor

PySentinel extends the original **System Health Snapshot** while preserving its core features: disk total/used/free space and free percentage, recursive folder-size calculation, top-five largest files, human-readable sizes, interactive folder selection, and append-only `health_log.txt` logging.

It adds an object-oriented check framework, JSON configuration, configurable disk thresholds, OK/WARN/FAIL statuses, JSON monitoring history, a history summary command, and unit tests. It uses only the Python standard library.

## Run

```bash
python main.py
python main.py --path "C:/Users/YourName/Documents"
python main.py --summary
python main.py --config config.example.json
```

Leave `monitored_folder` empty in `config.json` to choose a folder interactively. Configure `top_files`, `history_file`, `history_limit`, `text_log_file`, and the two disk thresholds in the same file.

## Tests

```bash
python -m unittest discover -s tests -v
```

## Structure

- `main.py` — CLI and application flow
- `checks.py` — abstract base class and monitoring checks
- `config.py` — JSON configuration and validation
- `history.py` — JSON history and text log
- `reporting.py` — terminal report and summary
- `utils.py` — readable file-size formatting
- `tests/` — unit tests
