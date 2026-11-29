"""Run the ideal-chain and deletion-step scorer on invented CPU-only inputs."""

import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")


def write_jsonl(path, records):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "".join(json.dumps(record, ensure_ascii=False) + "\n" for record in records),
        encoding="utf-8",
    )


def main():
    scorer = Path(__file__).resolve().parents[1] / "m222/reference/score_ruler.py"
    with TemporaryDirectory(prefix="ledgercredit-ideal-demo-") as temporary:
        root = Path(temporary)
        ideal = root / "ideal"
        trajectory = "fictional-greenhouse"
        labels = {"1": ["有进展"], "2": ["重复核实"], "3": []}
        write_json(ideal / "IDEAL_LABELS.internal.json", {"labels": {trajectory: labels}})
        write_json(ideal / "HOLDOUT_LABELS.internal.json", {"labels": {}})
        write_json(ideal / "IDEAL_CHAIN_FIELDS.internal.json", {"main": [trajectory], "holdout": []})

        results = root / "run/results"
        rows = [{"step": int(step), "mechanisms": mechanisms} for step, mechanisms in labels.items()]
        for pass_name in ("a", "b"):
            write_jsonl(results / "BCP10" / trajectory / f"{pass_name}.jsonl", rows)
        write_jsonl(results / "V31" / trajectory / "a.jsonl", rows[:2])

        stage_table = root / "deletion.jsonl"
        write_jsonl(stage_table, [
            {"class": "A", "subtype": "重做", "trajectory_id": trajectory, "steps": [1]},
            {"class": "A", "subtype": "绕过", "trajectory_id": trajectory, "steps": [2]},
        ])
        env = dict(os.environ, LEDGERCREDIT_IDEAL_DIR=str(ideal), LEDGERCREDIT_STAGE_TABLE=str(stage_table))
        run = subprocess.run(
            [sys.executable, str(scorer), "--format", "v21", "--root", str(root)],
            env=env, check=True, encoding="utf-8", capture_output=True,
        )
        assert "角色 3/3" in run.stdout and "两遍角色一致 3/3" in run.stdout
        print(run.stdout, end="")


if __name__ == "__main__":
    main()
