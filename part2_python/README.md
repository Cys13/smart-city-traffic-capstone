# Smart City Traffic Analytics - Part 2 (Python)

Hourly traffic-volume analytics for Interstate 94 (Minneapolis-St Paul, October 2012 - September 2018).
This part of the capstone covers the Python data pipeline: loading and validating the raw CSV,
cleaning it, engineering features, plotting the patterns and querying the result from a small CLI.


---

## 1. Project structure

```
part2_python/
├── pipeline.py              # Task 1: load, validate schema, clean, save data/processed/traffic_clean.csv
├── feature_engineering.py   # Task 2: time/weather/scaled features + congestion category
├── visualizations.py        # Task 3: five Matplotlib figures in figures/
├── traffic_app.py           # Task 4: mini CLI (at, peak, compare, recommend, weather)
├── logging_setup.py         # single configure_logging() used by the entry points only
├── README.md
├── report.docx
├── pipeline.log  
├── data/
│   ├── raw/
│   │   └── metro_interstate_traffic_volume.csv     # raw export, never modified
│   └── processed/
│       ├── traffic_clean.csv                       # output of pipeline.py
│       └── traffic_features.csv                    # output of feature_engineering.py
├── figures/  
      

```

---


## 2. How to run

Stage by stage:
1. go to project folder in cmd:cd C:\xxx\smart-city-traffic-capstone\part2_python\
```bash
python pipeline.py                       # raw CSV -> data/processed/traffic_clean.csv
python feature_engineering.py            # cleaned CSV -> data/processed/traffic_features.csv
python visualizations.py                 # features CSV -> figures/*.png
```

### Mini CLI (`traffic_app.py`)

| Command | What it answers | Example |
|---|---|---|
| `at` | traffic and conditions at one timestamp | `python traffic_app.py at --datetime "2018-06-15 08:00"` |
| `peak` | busiest hours of the day (all / weekday / weekend) | `python traffic_app.py peak --top 5 --scope weekday` |
| `compare` | weekday vs weekend traffic | `python traffic_app.py compare` |
| `recommend` | quietest hours and best 3-hour window for a date or weekday | `python traffic_app.py recommend --day Wednesday` / `--date 2018-06-16` |
| `weather` | weather + traffic summary for one day | `python traffic_app.py weather --date 2018-06-15` |



## 4. Logging configuration

* `logging_setup.py` holds a single `configure_logging(debug)` function. It is called **only** from
  the `main()` of an entry-point script (`run_all.py`, `pipeline.py`, `feature_engineering.py`,
  `visualizations.py`, `traffic_app.py`), never at import time.
* Every module uses `logger = logging.getLogger(__name__)`, so each line names its module
  (`pipeline`, `feature_engineering`, `visualizations`, `traffic_app`).
* Two handlers: console (stdout) and a file. Format:
  `2026-11-26 13:54:59 | WARNING  | pipeline | Removed 17 exact duplicate row(s) ...`
  (timestamp, level, module, message).
* Files: `logs/pipeline.log` for a normal run, `logs/pipeline_debug.log` for a `--debug` run.
  Each run starts a fresh file.
* Levels:
  * **DEBUG** - internal detail: raw dtypes, timestamp grid, per-month imputation reference counts,
    quartile thresholds. Only with `--debug`.
  * **INFO** - a step finished (rows loaded, shape before/after, figure saved, command invoked).
  * **WARNING** - data dropped, modified or imputed, always with the count and the reason.
  * **ERROR** - a step could not finish; logged with `exc_info=True` and the process exits with
    status 1 instead of raising an unhandled traceback.
* No `print()` is used for status anywhere; `traffic_app.py` uses `print()` only for the answer.

---

