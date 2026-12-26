import subprocess
import sys
from pathlib import Path


def test_builder_stages_files(tmp_path: Path) -> None:
    repo_root = Path(__file__).resolve().parents[1]
    result = subprocess.run(
        [
            sys.executable,
            str(repo_root / "build_safenexar_iso.py"),
            "--root",
            str(tmp_path),
            "--stage-only",
        ],
        check=False,
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0, result.stderr
    assert "Staged and validated" in result.stdout
