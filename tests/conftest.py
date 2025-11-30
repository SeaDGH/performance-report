import pytest
from pathlib import Path

@pytest.fixture
def example_csv(tmp_path: Path):
    p = tmp_path / 'example.csv'
    p.write_text(
        "name,position,completed_tasks,performance,skills,team,experience_years\n"
        "Alex Ivanov,Backend Developer,45,4.8,\"Python, Django\",API Team,5\n"
        "Maria Petrova,Frontend Developer,38,4.7,\"React, TypeScript\",Web Team,4\n"
        "John Smith,Data Scientist,29,4.6,\"Python, ML\",AI Team,3\n"
        "Anna Lee,DevOps Engineer,52,4.9,\"AWS, Kubernetes\",Infra,6\n"
    )
    return p
