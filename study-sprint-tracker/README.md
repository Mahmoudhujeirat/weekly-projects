# Study Sprint Tracker
A dependency-free Python CLI for recording study sessions and aggregating minutes by subject.

## Run (Python 3.9+)
```sh
python tracker.py add Algorithms 45
python tracker.py add Mathematics 30
python tracker.py list
python tracker.py stats
python -m unittest discover -s tests -v
```
Data is stored locally in `sessions.json`. Use `--file PATH` before the command to select another file. No network access is required.
