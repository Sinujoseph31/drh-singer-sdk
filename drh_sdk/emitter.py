
import json
import sys
import datetime
from jsonschema import validate, ValidationError
from .schema import SCHEMAS

class DRHSingerEmitter:
    """
    Decoupled Singer Validator and Emitter for DRH Project.
    Handles Schema Emission, Record Validation, Record Emission, and State Emission.
    """

    def __init__(self):
        """
        Initialize the emitter.
        """
        self.schemas = SCHEMAS

    def _serialize_datetime(self, obj):
        """
        Helper to serialize datetime objects to string for JSON.
        """
        if isinstance(obj, (datetime.date, datetime.datetime)):
            return obj.isoformat()
        raise TypeError(f"Type {type(obj)} not serializable")

    def _write_stdout(self, message_dict):
        """
        Writes a dictionary as a JSON line to stdout.
        """
        sys.stdout.write(json.dumps(message_dict, default=self._serialize_datetime) + "\n")
        sys.stdout.flush()

    def emit_schema(self, stream_name):
        """
        Emits the standard JSON schema for a given stream name.
        
        Args:
            stream_name (str): The name of the stream (e.g., 'cgm_tracing').
        """
        if stream_name not in self.schemas:
            raise ValueError(f"Schema for stream '{stream_name}' not defined in DRH SDK.")
        
        # Schema registry now returns (schema_dict, key_properties_list)
        schema, key_properties = self.schemas[stream_name]
        
        message = {
            "type": "SCHEMA",
            "stream": stream_name,
            "schema": schema,
            "key_properties": key_properties
        }
        
        self._write_stdout(message)

    def emit_record(self, stream_name, data):
        """
        Validates data against the schema and emits a Singer RECORD message.
        
        Args:
            stream_name (str): The name of the stream.
            data (dict): The data record to emit.
        
        Raises:
            ValueError: If stream is unknown.
            jsonschema.ValidationError: If data does not match the schema.
        """
        if stream_name not in self.schemas:
            raise ValueError(f"Unknown stream '{stream_name}'")

        schema, _ = self.schemas[stream_name]

        # validate raises ValidationError if invalid
        try:
            validate(instance=data, schema=schema)
        except ValidationError as e:
            # We raise a descriptive error as requested
            raise ValidationError(f"Data validation failed for stream '{stream_name}': {e.message}. Data: {data}")

        message = {
            "type": "RECORD",
            "stream": stream_name,
            "record": data,
            # optional: "time_extracted": datetime.datetime.utcnow().isoformat()
        }
        
        self._write_stdout(message)

    def emit_state(self, state_data):
        """
        Emits a Singer STATE message.
        
        Args:
            state_data (dict): The state dictionary (e.g., cursor positions).
        """
        message = {
            "type": "STATE",
            "value": state_data
        }
        self._write_stdout(message)
