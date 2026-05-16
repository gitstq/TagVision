"""
Export utilities for saving tagging results in various formats.
"""

import os
import json
import csv
import io
from typing import List, Union


def save_single_result(result, output_path: str):
    """Save a single tagging/classification result to file.

    Args:
        result: TagResult or ClassifyResult instance.
        output_path: Output file path.
    """
    data = result.to_dict()
    ext = os.path.splitext(output_path)[1].lower()

    if ext == ".json":
        _save_json([data], output_path)
    elif ext == ".csv":
        _save_csv([data], output_path)
    elif ext in (".yaml", ".yml"):
        _save_yaml([data], output_path)
    else:
        # Default to JSON
        _save_json([data], output_path)


def save_batch_results(results: List, output_path: str, fmt: str = "json"):
    """Save batch results to file.

    Args:
        results: List of TagResult or ClassifyResult instances.
        output_path: Output file path.
        fmt: Export format (json, csv, yaml).
    """
    # Convert to dicts
    data_list = []
    for r in results:
        if hasattr(r, "to_dict"):
            data_list.append(r.to_dict())
        elif isinstance(r, dict):
            data_list.append(r)
        else:
            data_list.append(str(r))

    if fmt == "json":
        _save_json(data_list, output_path)
    elif fmt == "csv":
        _save_csv(data_list, output_path)
    elif fmt == "yaml":
        _save_yaml(data_list, output_path)
    else:
        _save_json(data_list, output_path)


def _save_json(data: list, path: str):
    """Save data as JSON."""
    os.makedirs(os.path.dirname(path) if os.path.dirname(path) else ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def _save_csv(data: list, path: str):
    """Save data as CSV.

    For tagging results, creates columns: filename, tag_rank, tag_name, tag_score.
    For classification results, creates columns: filename, label, score.
    """
    os.makedirs(os.path.dirname(path) if os.path.dirname(path) else ".", exist_ok=True)

    rows = []
    for item in data:
        filename = item.get("filename", "unknown")

        if "tags" in item:
            # Tagging result
            for tag in item.get("tags", []):
                rows.append({
                    "filename": filename,
                    "rank": tag.get("rank", ""),
                    "tag": tag.get("tag", ""),
                    "score": tag.get("score", ""),
                })
        elif "classification" in item:
            # Classification result
            for cls in item.get("classification", []):
                rows.append({
                    "filename": filename,
                    "label": cls.get("label", ""),
                    "score": cls.get("score", ""),
                })
        else:
            rows.append({"filename": filename, "data": json.dumps(item, ensure_ascii=False)})

    if rows:
        fieldnames = list(rows[0].keys())
        with open(path, "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)


def _save_yaml(data: list, path: str):
    """Save data as YAML (simple implementation without PyYAML dependency)."""
    os.makedirs(os.path.dirname(path) if os.path.dirname(path) else ".", exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        f.write("# TagVision Export Results\n")
        f.write(f"# Generated: {_now_iso()}\n")
        f.write(f"# Total items: {len(data)}\n\n")

        for i, item in enumerate(data):
            f.write(f"- item_{i + 1}:\n")
            _write_yaml_dict(f, item, indent=2)
            f.write("\n")


def _write_yaml_dict(f, data: dict, indent: int = 0):
    """Write a dictionary as YAML (simple implementation)."""
    prefix = " " * indent

    for key, value in data.items():
        if isinstance(value, dict):
            f.write(f"{prefix}{key}:\n")
            _write_yaml_dict(f, value, indent + 2)
        elif isinstance(value, list):
            f.write(f"{prefix}{key}:\n")
            for item in value:
                if isinstance(item, dict):
                    f.write(f"{prefix}  -\n")
                    _write_yaml_dict(f, item, indent + 4)
                else:
                    f.write(f"{prefix}  - {item}\n")
        elif isinstance(value, str):
            # Quote strings that might need it
            if any(c in value for c in ":#{}[],&*?|>!%@`\"'"):
                f.write(f'{prefix}{key}: "{value}"\n')
            else:
                f.write(f"{prefix}{key}: {value}\n")
        elif isinstance(value, (int, float)):
            f.write(f"{prefix}{key}: {value}\n")
        elif value is None:
            f.write(f"{prefix}{key}: null\n")
        else:
            f.write(f'{prefix}{key}: "{value}"\n')


def _now_iso() -> str:
    """Get current time in ISO format."""
    import time
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
