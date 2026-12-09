import subprocess
import sys


def test_python_version():
    assert sys.version_info >= (3, 11)


def test_pipeline_stub_runs():
    result = subprocess.run(
        [sys.executable, "-m", "pipeline.run"], capture_output=True, text=True
    )
    assert result.returncode == 0
    assert "finished OK" in result.stdout
