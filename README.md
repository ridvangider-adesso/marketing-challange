# Revenue Table
This repository contains code for creating and populating the table `revenue` from the source tables `sales` and `product`. It provides both a python application and an SQL script.

The python application has no 3rd party dependencies. It only uses the builtin python modules. It can be run via `uv` as follows: `uv run --no-dev src/marketing_challenge/main.py` or `uv run src/marketing_challenge/main.py`. The second command also installs the dev packages (eg. pytest, ruff, etc.). The application requires an SQLite database file. The location of this db file could be set in `config.json`

The python application contains more than the ETL code. It also contains abstract and auxillary classes/methods to generalize the pipeline development process