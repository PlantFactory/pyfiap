# pyfiap

Python library for FIAP (IEEE 1888).

https://github.com/PlantFactory/pyfiap

Copyright 2016, Hiromasa Ihara
Licensed under the MIT license.

## Requirements

- Python 3
- suds 1.1.0 or later

Tested environment:

- Debian 12 (Bookworm)
- Python 3.11.2
- suds 1.1.2 and 1.2.0
- BeagleBone Green (ARMv7)

## How to Install

Using a Python virtual environment is recommended.

### Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

### Windows

```bat
python -m venv venv
venv\Scripts\activate
```

### Install directly from GitHub

```bash
python -m pip install git+https://github.com/PlantFactory/pyfiap.git
```

### Install from source

```bash
git clone https://github.com/PlantFactory/pyfiap.git
cd pyfiap
python -m pip install .
```

The required dependency (suds) will be installed automatically.

## How to Use

### Read the latest data

```python
import pyfiap

fiap = pyfiap.fiap.APP("http://your-server/axis2/services/FIAPStorage?wsdl")

point_id = "http://example.com/temperature"

result = fiap.fetch_latest(point_id)
print(result)
```

### Read data within a specified time range

```python
import datetime
import pyfiap

fiap = pyfiap.fiap.APP("http://your-server/axis2/services/FIAPStorage?wsdl")

point_id = "http://example.com/temperature"

today = datetime.datetime.now().astimezone()
yesterday = today - datetime.timedelta(days=1)

result = fiap.fetch_by_time(point_id, yesterday, today)

for record in result:
    print(record)
```

### Write data

```python
import datetime
import pyfiap

fiap = pyfiap.fiap.APP("http://your-server/axis2/services/FIAPStorage?wsdl")

today = datetime.datetime.now().astimezone()

fiap.write([
    ["http://example.com/temperature", "25.0", today],
    ["http://example.com/humidity", "60.0", today]
])
```

Replace the WSDL URL and point IDs with those of your FIAP server.

The fetch methods return a list of dictionaries containing `point_id`, `value`, and `time`.

Additional examples are available in the sample directory.

## Compatibility

The original implementation used suds-jurko.

To support modern Python environments, pyfiap now uses the maintained suds package.

The existing FIAP API is preserved.
