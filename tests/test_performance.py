from reports.performance import PerformanceReport
from utils.io import read_csv_files

def test_performance_report_aggregation(example_csv):
    rows = read_csv_files([example_csv])
    rpt = PerformanceReport()
    headers, data = rpt.run(rows)
    assert headers == ['Position', 'Average Performance']
    assert len(data) == 4
    positions = {r[0]: r[1] for r in data}
    assert positions['DevOps Engineer'] == 4.9
    assert positions['Backend Developer'] == 4.8

def test_handles_multiple_files(tmp_path, example_csv):
    p2 = tmp_path / 'extra.csv'
    p2.write_text(
        "name,position,completed_tasks,performance,skills,team,experience_years\n"
        "Another,Backend Developer,10,5.0,\"Python\",API Team,1\n"
    )
    rows = read_csv_files([example_csv, p2])
    rpt = PerformanceReport()
    headers, data = rpt.run(rows)
    positions = {r[0]: r[1] for r in data}
    assert positions['Backend Developer'] == 4.9
