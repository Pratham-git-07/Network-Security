
import pandas as pd
import yaml
from pathlib import Path
import os

def create_schema_yaml(csv_file_path, schema_file_path):
    try:
        df = pd.read_csv(csv_file_path)

        # Generate schema
        schema = {
            "columns": {
                column: str(dtype)
                for column, dtype in df.dtypes.items()
            },
            "numerical_columns": (
                df.select_dtypes(include="number")
                .columns.tolist()
            )
        }

        # Create schema directory if it doesn't exist
        schema_path = Path(schema_file_path)
        schema_path.parent.mkdir(parents=True, exist_ok=True)

        # Write schema to YAML file
        with open(schema_path, "w", encoding="utf-8") as file:
            yaml.safe_dump(
                schema,
                file,
                sort_keys=False
            )

        print(f"Schema generated successfully: {schema_path}")

        return schema
    except Exception as e:
        raise e


csv_path = os.path.join("network_data", "Phishing_Data.csv")
schema_path = os.path.join("data_schema", "schema.yaml")

create_schema_yaml(csv_path, schema_path)