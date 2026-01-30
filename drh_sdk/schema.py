
# JSON Schemas for DRH Data Streams
# Based on DRH (Diabetes Research Hub) Standard and Synthetic Data Structure

# Common Types
STRING = {"type": ["string", "null"]}
NUMBER = {"type": ["number", "null"]}
INTEGER = {"type": ["integer", "null"]}
BOOLEAN = {"type": ["boolean", "null"]}
DATETIME = {"type": "string", "format": "date-time"} # ISO8601

# Stream Schemas

# Stream Schemas

COMBINED_CGM_TRACING = {
    "type": "object",
    "properties": {
        "tenant_id": STRING,
        "study_id": STRING,
        "participant_id": STRING,
        "Date_Time": STRING,
        "CGM_Value": NUMBER
    },
    "required": ["tenant_id", "study_id", "participant_id", "Date_Time", "CGM_Value"]
}

CGM_FILE_METADATA = {
    "type": "object",
    "properties": {
        "metadata_id": {"type": "string"},
        "devicename": STRING,
        "device_id": STRING,
        "source_platform": STRING,
        "patient_id": STRING,
        "file_name": STRING,
        "file_format": STRING,
        "file_upload_date": DATETIME,
        "data_start_date": DATETIME,
        "data_end_date": DATETIME,
        "map_field_of_cgm_date": STRING,
        "map_field_of_cgm_value": STRING,
        "study_id": STRING,
        "map_field_of_patient_id": STRING,
        "tenant_id": STRING,
        "tenant_name": STRING
    },
    "required": ["metadata_id", "file_name"]
}

PARTICIPANT = {
    "type": "object",
    "properties": {
        "participant_id": {"type": "string"},
        "study_id": STRING,
        "site_id": STRING,
        "diagnosis_icd": STRING,
        "med_rxnorm": STRING,
        "treatment_modality": STRING,
        "gender": STRING,
        "race_ethnicity": STRING,
        "age": STRING,
        "bmi": STRING,
        "baseline_hba1c": STRING,
        "diabetes_type": STRING,
        "study_arm": STRING,
        "tenant_id": STRING,
        "tenant_name": STRING
    },
    "required": ["participant_id"]
}

SITE = {
    "type": "object",
    "properties": {
        "study_id": STRING,
        "site_id": {"type": "string"},
        "site_name": STRING,
        "site_type": STRING,
        "tenant_id": STRING,
        "tenant_name": STRING
    },
    "required": ["site_id"]
}

STUDY = {
    "type": "object",
    "properties": {
        "study_id": {"type": "string"},
        "study_name": STRING,
        "start_date": DATETIME,
        "end_date": DATETIME,
        "treatment_modalities": STRING,
        "funding_source": STRING,
        "nct_number": STRING,
        "study_description": STRING,
        "tenant_id": STRING,
        "tenant_name": STRING
    },
    "required": ["study_id"]
}

INVESTIGATOR = {
    "type": "object",
    "properties": {
        "investigator_id": {"type": "string"},
        "investigator_name": STRING,
        "email": STRING,
        "institution_id": STRING,
        "study_id": STRING,
        "tenant_id": STRING,
        "tenant_name": STRING
    },
    "required": ["investigator_id"]
}

INSTITUTION = {
    "type": "object",
    "properties": {
        "institution_id": {"type": "string"},
        "institution_name": STRING,
        "city": STRING,
        "state": STRING,
        "country": STRING,
        "tenant_id": STRING,
        "tenant_name": STRING
    },
    "required": ["institution_id"]
}

# Represents the lab entity, not lab results
LAB = {
    "type": "object",
    "properties": {
        "lab_id": {"type": "string"},
        "lab_name": STRING,
        "lab_pi": STRING,
        "institution_id": STRING,
        "study_id": STRING,
        "tenant_id": STRING,
        "tenant_name": STRING
    },
    "required": ["lab_id"]
}

AUTHOR = {
    "type": "object",
    "properties": {
        "author_id": {"type": "string"},
        "name": STRING,
        "email": STRING,
        "investigator_id": STRING,
        "study_id": STRING,
        "tenant_id": STRING,
        "tenant_name": STRING
    },
    "required": ["author_id"]
}

PUBLICATION = {
    "type": "object",
    "properties": {
        "publication_id": {"type": "string"},
        "publication_title": STRING,
        "digital_object_identifier": STRING,
        "publication_site": STRING,
        "study_id": STRING,
        "tenant_id": STRING,
        "tenant_name": STRING
    },
    "required": ["publication_id"]
}

FITNESS_DATA = {
    "type": "object",
    "properties": {
        "fitness_id": {"type": "string"},
        "participant_id": {"type": "string"},
        "date": STRING, # YYYY-MM-DD
        "steps": INTEGER,
        "exercise_minutes": NUMBER,
        "calories_burned": NUMBER,
        "distance": NUMBER,
        "heart_rate": NUMBER,
        "timestamp": DATETIME # keeping for consistency if derived
    },
    "required": ["fitness_id", "participant_id", "date"]
}

FITNESS_FILE_METADATA = {
    "type": "object",
    "properties": {
        "fitness_meta_id": {"type": "string"},
        "participant_id": {"type": "string"},
        "file_name": {"type": "string"},
        "source": STRING,
        "file_format": STRING
    },
    "required": ["fitness_meta_id", "file_name"]
}

MEAL_DATA = {
    "type": "object",
    "properties": {
        "meal_id": {"type": "string"},
        "participant_id": {"type": "string"},
        "meal_time": DATETIME,
        "calories": INTEGER,
        "meal_type": STRING,
        "timestamp": DATETIME, # Derived for singer consistency
        "carbohydrates_grams": NUMBER,
        "proteins_grams": NUMBER,
        "fats_grams": NUMBER,
        "description": STRING
    },
    "required": ["meal_id", "participant_id", "meal_time"]
}

MEAL_FILE_METADATA = {
    "type": "object",
    "properties": {
        "meal_meta_id": {"type": "string"},
        "participant_id": {"type": "string"},
        "file_name": {"type": "string"},
        "source": STRING,
        "file_format": STRING
    },
    "required": ["meal_meta_id", "file_name"]
}

DRH_VALIDATION_REPORTS = {
    "type": "object",
    "properties": {
        "timestamp": DATETIME,
        "folder_name": STRING,
        "tenant_id": STRING,
        "tenant_name": STRING,
        "overall_status": {"type": "string"},
        "report_json": STRING
    },
    "required": ["overall_status", "timestamp"]
}

DRH_DIAGNOSTICS = {
    "type": "object",
    "properties": {
        "record_id": STRING,
        "check_id": {"type": "integer"}, # Static Category ID
        "check_name": STRING,
        "status": STRING,
        "details": STRING
    },
    "required": ["record_id", "check_id", "check_name", "status"]
}

RAW_CGM_TRACING = {
    "type": "object",
    "properties": {
        "raw_id": {"type": "string"}, # Unique identifier for this specific file upload or tracing set 
        "raw_file_name": STRING, # The name of the source CSV file (e.g., cgm_tracing_P001.csv)
        "raw_data_payload": {"type": "object", "additionalProperties": True} # JSON The full content of the tracing file converted from CSV to a list of JSON objects
    },
    "required": ["raw_id", "raw_file_name", "raw_data_payload"]
}

RAW_FITNESS_DATA = {
    "type": "object",
    "properties": {
        "raw_id": {"type": "string"}, 
        "raw_file_name": STRING, 
        "raw_data_payload": {"type": "object", "additionalProperties": True} 
    },
    "required": ["raw_id", "raw_file_name", "raw_data_payload"]
}

RAW_MEAL_DATA = {
    "type": "object",
    "properties": {
        "raw_id": {"type": "string"}, 
        "raw_file_name": STRING, 
        "raw_data_payload": {"type": "object", "additionalProperties": True} 
    },
    "required": ["raw_id", "raw_file_name", "raw_data_payload"]
}


# Registry of all schemas and their primary keys
# Format: "stream_name": (SCHEMA_DICT, KEY_PROPERTIES_LIST)
SCHEMAS = {
    "combined_cgm_tracing": (COMBINED_CGM_TRACING, ["participant_id", "Date_Time"]),
    "cgm_file_metadata": (CGM_FILE_METADATA, ["file_name"]),
    "participant": (PARTICIPANT, ["participant_id"]),
    "site": (SITE, ["site_id"]),
    "study": (STUDY, ["study_id"]),
    "investigator": (INVESTIGATOR, ["investigator_id"]),
    "institution": (INSTITUTION, ["institution_id"]),
    "lab": (LAB, ["lab_id"]),
    "author": (AUTHOR, ["author_id"]),
    "publication": (PUBLICATION, ["publication_id"]),
    "fitness_data": (FITNESS_DATA, ["participant_id", "timestamp"]),
    "fitness_file_metadata": (FITNESS_FILE_METADATA, ["file_name"]),
    "meal_data": (MEAL_DATA, ["participant_id", "timestamp"]),
    "meal_file_metadata": (MEAL_FILE_METADATA, ["file_name"]),
    "drh_validation_reports": (DRH_VALIDATION_REPORTS, ["timestamp"]),
    "drh_diagnostics": (DRH_DIAGNOSTICS, ["record_id"]),
    "raw_cgm_tracing": (RAW_CGM_TRACING, ["raw_id"]),
    "raw_fitness_data": (RAW_FITNESS_DATA, ["raw_id"]),
    "raw_meal_data": (RAW_MEAL_DATA, ["raw_id"])
}
