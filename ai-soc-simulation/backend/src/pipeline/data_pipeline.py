from typing import List, Dict
import pandas as pd

class DataPipeline:
    def __init__(self, csv_file: str):
        self.csv_file = csv_file
        self.data = self.load_data()

    def load_data(self) -> pd.DataFrame:
        """Load threat intelligence data from a CSV file."""
        return pd.read_csv(self.csv_file)

    def normalize_data(self) -> pd.DataFrame:
        """Normalize the data for processing."""
        # Example normalization: Convert severity to a numerical scale
        severity_mapping = {
            'Low': 1,
            'Medium': 2,
            'High': 3
        }
        self.data['Severity'] = self.data['Severity'].map(severity_mapping)
        return self.data

    def replay_events(self, event_time: str) -> List[Dict]:
        """Replay events based on a given event time."""
        # Placeholder for event replay logic
        events = self.data[self.data['IOC'] == event_time].to_dict(orient='records')
        return events

    def run_pipeline(self):
        """Execute the data pipeline."""
        normalized_data = self.normalize_data()
        # Further processing can be added here
        return normalized_data

# Example usage
if __name__ == "__main__":
    pipeline = DataPipeline(csv_file='data/threat_intelligence.csv')
    processed_data = pipeline.run_pipeline()
    print(processed_data)