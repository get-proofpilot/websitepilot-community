from websitepilot_community.cli import main


def test_cli_demo_runs_without_api_keys(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    code = main(["demo", "--output", str(tmp_path / "out")])

    assert code == 0
    assert (tmp_path / "out" / "websitepilot" / "audit.md").exists()
    assert (tmp_path / "out" / "salespilot" / "leads.csv").exists()
