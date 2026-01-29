# DRH Singer SDK

[![Python 3.6+](https://img.shields.io/badge/python-3.6+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Standardized Singer Protocol SDK for Diabetes Research Hub (DRH) data ingestion.

## Overview

The DRH Singer SDK provides a robust, schema-validated implementation of the Singer protocol specifically designed for diabetes research data. It handles CGM (Continuous Glucose Monitoring) data from multiple manufacturers, along with comprehensive study metadata, participant information, and auxiliary data streams.

## Features

- ✅ **14 Standardized Data Streams** - Complete coverage of diabetes research data
- ✅ **JSON Schema Validation** - Automatic validation of all emitted records
- ✅ **Multi-Format Support** - Handles various CGM manufacturer formats
- ✅ **Type Safety** - Strongly typed schemas with clear data contracts
- ✅ **Singer Protocol Compliant** - Full adherence to Singer specification

## Installation

### From Git (Recommended)

```bash
pip install git+https://github.com/YOUR_USERNAME/drh-singer-sdk.git
```

### From PyPI (Coming Soon)

```bash
pip install drh-singer-sdk
```

### For Development

```bash
git clone https://github.com/YOUR_USERNAME/drh-singer-sdk.git
cd drh-singer-sdk
pip install -e .
```

## Quick Start

```python
from drh_sdk import DRHSingerEmitter

# Initialize emitter
emitter = DRHSingerEmitter()

# Emit schema for a stream
emitter.emit_schema("cgm_tracing")

# Emit a record
record = {
    "participant_id": "P-001",
    "timestamp": "2024-01-01T12:00:00Z",
    "glucose_value": 120.0,
    "units": "mg/dL",
    "device_id": "Dexcom_G7",
    "record_type": "CGM"
}
emitter.emit_record("cgm_tracing", record)

# Emit state (for incremental sync)
state = {
    "bookmarks": {
        "cgm_tracing": {
            "last_timestamp": "2024-01-01T12:00:00Z"
        }
    }
}
emitter.emit_state(state)
```

## Supported Data Streams

### Core Clinical Data
- **`cgm_tracing`** - Continuous glucose measurements with timestamps
- **`participant`** - Study participant demographics and clinical information
- **`meal_data`** - Meal logging with nutritional information
- **`fitness_data`** - Physical activity and fitness metrics

### Study Metadata
- **`study`** - Study-level metadata (protocols, dates, funding)
- **`site`** - Study site information
- **`investigator`** - Principal investigators and research staff
- **`institution`** - Participating institutions
- **`lab`** - Laboratory information
- **`publication`** - Associated research publications
- **`author`** - Publication authors

### File Metadata
- **`cgm_file_metadata`** - Metadata for CGM data files
- **`meal_file_metadata`** - Metadata for meal data files
- **`fitness_file_metadata`** - Metadata for fitness data files

### Validation & Diagnostics
- **`drh_diagnostics`** - Granular validation check results
- **`drh_validation_reports`** - Validation summary reports

## Schema Reference

### CGM Tracing Schema

```json
{
  "participant_id": "string (required)",
  "timestamp": "string (ISO 8601, required)",
  "glucose_value": "number (required)",
  "units": "string (required, e.g., 'mg/dL')",
  "device_id": "string (optional)",
  "record_type": "string (optional, e.g., 'CGM')"
}
```

### Participant Schema

```json
{
  "participant_id": "string (required)",
  "study_id": "string (required)",
  "site_id": "string (optional)",
  "diagnosis_icd": "string (optional)",
  "med_rxnorm": "string (optional)",
  "treatment_modality": "string (optional)",
  "gender": "string (optional)",
  "race_ethnicity": "string (optional)",
  "age": "string (optional)",
  "bmi": "string (optional)",
  "baseline_hba1c": "string (optional)",
  "diabetes_type": "string (optional)",
  "study_arm": "string (optional)",
  "tenant_id": "string (optional)",
  "tenant_name": "string (optional)"
}
```

## API Reference

### `DRHSingerEmitter`

Main class for emitting Singer-compliant messages.

#### Methods

##### `emit_schema(stream_name: str) -> None`
Emits the JSON schema for a given stream.

**Parameters:**
- `stream_name` (str): Name of the stream (e.g., "cgm_tracing")

**Example:**
```python
emitter.emit_schema("cgm_tracing")
```

##### `emit_record(stream_name: str, record: dict) -> None`
Emits a data record for a given stream with automatic validation.

**Parameters:**
- `stream_name` (str): Name of the stream
- `record` (dict): Record data matching the stream's schema

**Raises:**
- `jsonschema.ValidationError`: If record doesn't match schema

**Example:**
```python
record = {
    "participant_id": "P-001",
    "timestamp": "2024-01-01T12:00:00Z",
    "glucose_value": 120.0,
    "units": "mg/dL"
}
emitter.emit_record("cgm_tracing", record)
```

##### `emit_state(state: dict) -> None`
Emits a state message for incremental sync.

**Parameters:**
- `state` (dict): State information with bookmarks

**Example:**
```python
state = {
    "bookmarks": {
        "cgm_tracing": {"last_timestamp": "2024-01-01T12:00:00Z"}
    }
}
emitter.emit_state(state)
```

## Output Format

The SDK outputs newline-delimited JSON (JSONL) following the Singer specification:

```json
{"type": "SCHEMA", "stream": "cgm_tracing", "schema": {...}, "key_properties": ["participant_id", "timestamp"]}
{"type": "RECORD", "stream": "cgm_tracing", "record": {"participant_id": "P-001", "timestamp": "2024-01-01T12:00:00Z", "glucose_value": 120.0, "units": "mg/dL"}}
{"type": "STATE", "value": {"bookmarks": {"cgm_tracing": {"last_timestamp": "2024-01-01T12:00:00Z"}}}}
```

## Dependencies

- `jsonschema>=4.0.0` - JSON schema validation

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Related Projects

- [DRH Singer Taps](https://github.com/YOUR_USERNAME/DRH-singer) - Singer taps for Dexcom, Simplera, and other CGM manufacturers
