#!/usr/bin/env python3
"""
Defect Statistics Analysis Tool
Performs multi-dimensional statistical analysis on defect data
"""

import json
import sys
import os
from datetime import datetime
from pathlib import Path
from collections import Counter, defaultdict


def load_defect_data(file_path):
    """Load defect data"""
    if not Path(file_path).exists():
        print(f"Warning: Defect data file does not exist: {file_path}")
        return {"findings": []}
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)


def analyze_by_severity(defects):
    """Statistics by severity with normalization mapping"""
    # Fuzzy match mapping table
    severity_map = {
        "critical": "P0-Critical", "p0": "P0-Critical", "p0-critical": "P0-Critical",
        "major": "P1-Major", "p1": "P1-Major", "p1-major": "P1-Major",
        "moderate": "P2-Moderate", "p2": "P2-Moderate", "p2-moderate": "P2-Moderate",
        "minor": "P3-Minor", "p3": "P3-Minor", "p3-minor": "P3-Minor",
        "suggestion": "P4-Trivial", "trivial": "P4-Trivial", "p4": "P4-Trivial", "p4-trivial": "P4-Trivial"
    }

    normalized_severities = []
    for d in defects:
        raw_sev = str(d.get("severity", "Unknown")).strip().lower()
        # Match mapping table, fallback to partial match or Unknown
        norm_sev = severity_map.get(raw_sev, "P2-Moderate" if "moderate" in raw_sev else "Unknown")
        normalized_severities.append(norm_sev)

    counter = Counter(normalized_severities)
    total = len(defects)
    result = {}
    for severity in ["P0-Critical", "P1-Major", "P2-Moderate", "P3-Minor", "P4-Trivial"]:
        count = counter.get(severity, 0)
        result[severity] = {
            "count": count,
            "percentage": round(count / total * 100, 2) if total > 0 else 0
        }
    return result


def analyze_by_phase(defects):
    """Statistics by discovery phase with robust format matching"""
    # Multi-format decoupling mapping table (underscore, lowercase, abbreviations)
    phase_map = {
        "static_analysis": "Static Analysis", "static analysis": "Static Analysis", "static": "Static Analysis",
        "unit_testing": "Unit Testing", "unit testing": "Unit Testing", "unit": "Unit Testing",
        "integration_testing": "Integration Testing", "integration testing": "Integration Testing", "integration": "Integration Testing",
        "functional_testing": "Functional Testing", "functional testing": "Functional Testing", "functional": "Functional Testing",
        "system_testing": "System Testing", "system testing": "System Testing", "system": "System Testing",
        "performance_testing": "Performance Testing", "performance testing": "Performance Testing", "performance": "Performance Testing",
        "security_testing": "Security Testing", "security testing": "Security Testing", "security": "Security Testing",
        "compatibility_testing": "Compatibility Testing", "compatibility testing": "Compatibility Testing", "compatibility": "Compatibility Testing"
    }

    normalized_phases = []
    for d in defects:
        # Tolerate both discovery_phase and phase field name variants
        raw_phase = d.get("discovery_phase") or d.get("phase") or "Unknown"
        raw_phase = str(raw_phase).strip().lower()
        normalized_phases.append(phase_map.get(raw_phase, "Unknown"))

    counter = Counter(normalized_phases)
    total = len(defects)
    result = {}

    standard_phases = [
        "Static Analysis", "Unit Testing", "Integration Testing", "Functional Testing",
        "System Testing", "Performance Testing", "Security Testing", "Compatibility Testing"
    ]

    for phase in standard_phases:
        count = counter.get(phase, 0)
        result[phase] = {
            "count": count,
            "percentage": round(count / total * 100, 2) if total > 0 else 0
        }
    return result


def analyze_by_module(defects):
    """Statistics by module"""
    counter = Counter(d.get("module", "Unknown") for d in defects)
    total = len(defects)
    result = {}
    for module, count in counter.most_common():
        result[module] = {
            "count": count,
            "percentage": round(count / total * 100, 2) if total > 0 else 0
        }
    return result


def analyze_by_category(defects):
    """Statistics by defect category"""
    counter = Counter(d.get("category", "Unknown") for d in defects)
    total = len(defects)
    result = {}
    for category, count in counter.most_common():
        result[category] = {
            "count": count,
            "percentage": round(count / total * 100, 2) if total > 0 else 0
        }
    return result


def calculate_defect_density(defects, total_lines):
    """Calculate defect density (defects per thousand lines of code)"""
    if total_lines == 0:
        return 0
    return round(len(defects) / (total_lines / 1000), 2)


def calculate_fix_rate(defects):
    """Calculate defect fix rate"""
    total = len(defects)
    if total == 0:
        return 0
    fixed = sum(1 for d in defects if d.get("status") in ["Fixed", "Closed"])
    return round(fixed / total * 100, 2)


def generate_statistics_report(defect_data, total_lines=0, output_path=None):
    """Generate defect statistics analysis report"""
    defects = defect_data.get("findings", [])

    severity_analysis = analyze_by_severity(defects)
    phase_analysis = analyze_by_phase(defects)
    module_analysis = analyze_by_module(defects)
    category_analysis = analyze_by_category(defects)
    defect_density = calculate_defect_density(defects, total_lines)
    fix_rate = calculate_fix_rate(defects)

    report = f"""# Defect Statistics Analysis Report

> Generated at: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
> Total Defects: {len(defects)}
> Total Lines of Code: {total_lines}
> Defect Density: {defect_density} per KLOC
> Fix Rate: {fix_rate}%

## 1. Distribution by Severity

| Severity | Count | Percentage |
|----------|-------|------------|
"""

    for severity, data in severity_analysis.items():
        report += f"| {severity} | {data['count']} | {data['percentage']}% |\n"

    report += f"""
## 2. Distribution by Discovery Phase

| Test Phase | Count | Percentage |
|-----------|-------|------------|
"""

    for phase, data in phase_analysis.items():
        if data["count"] > 0:
            report += f"| {phase} | {data['count']} | {data['percentage']}% |\n"

    report += """
## 3. Distribution by Module

| Module | Count | Percentage |
|--------|-------|------------|
"""

    for module, data in module_analysis.items():
        report += f"| {module} | {data['count']} | {data['percentage']}% |\n"

    report += """
## 4. Distribution by Defect Category

| Defect Category | Count | Percentage |
|----------------|-------|------------|
"""

    for category, data in category_analysis.items():
        report += f"| {category} | {data['count']} | {data['percentage']}% |\n"

    # Generate structured JSON data
    result_data = {
        "generated_at": datetime.now().isoformat(),
        "total_defects": len(defects),
        "total_lines": total_lines,
        "defect_density": defect_density,
        "fix_rate": fix_rate,
        "by_severity": severity_analysis,
        "by_phase": phase_analysis,
        "by_module": module_analysis,
        "by_category": category_analysis
    }

    if output_path:
        os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else ".", exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(report)

        # Also output JSON data
        json_path = output_path.replace(".md", ".json")
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(result_data, f, ensure_ascii=False, indent=2)

        print(f"Defect statistics report generated: {output_path}")
        print(f"Structured data generated: {json_path}")

    return result_data


def main():
    if len(sys.argv) < 3:
        print("Usage: python defect_statistics.py <defect_data_path> <output_path> [--lines=TotalLines]")
        print("  defect_data_path: Defect data JSON file path")
        print("  output_path: Output report path")
        print("  --lines: Total lines of code (for calculating defect density)")
        sys.exit(1)

    defect_path = sys.argv[1]
    output_path = sys.argv[2]
    total_lines = 0

    for arg in sys.argv[3:]:
        if arg.startswith("--lines="):
            total_lines = int(arg.split("=")[1])

    defect_data = load_defect_data(defect_path)
    generate_statistics_report(defect_data, total_lines, output_path)


if __name__ == "__main__":
    main()
