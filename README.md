# Custom CSV Parser from Scratch

## Objective
Implement a custom CSV reader and writer in Python without using the built-in csv module.
The goal is to understand low-level file parsing, state management, and performance trade-offs.

## Features
- Iterator-based CSV reader (streaming)
- Handles quoted fields, escaped quotes, and embedded newlines
- Custom CSV writer with proper escaping
- Benchmark comparison with Python csv module

## Project Structure
custom_csv/
- reader.py
- writer.py

benchmark.py  
generate_data.py  

## Usage

### Reading CSV
```python
from custom_csv.reader import CustomCsvReader

for row in CustomCsvReader("test_data.csv"):
    print(row)