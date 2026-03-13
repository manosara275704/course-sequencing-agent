def generate_report(weak_modules, dropoff_modules, low_engagement_modules, improvement_suggestions):

    report = []

    report.append("\n===== COURSE IMPROVEMENT REPORT =====\n")

    report.append("Weak Modules Detected:")
    for m in weak_modules["module"]:
        report.append(f"- {m}")

    report.append("\nModules With Low Completion:")
    for m in dropoff_modules["module"]:
        report.append(f"- {m}")

    report.append("\nModules With Low Engagement:")
    for m in low_engagement_modules["module"]:
        report.append(f"- {m}")

    report.append("\nRecommended Improvements:")
    for s in improvement_suggestions:
        report.append(f"- {s}")

    report.append("\nConclusion:")
    report.append(
        "The analysis indicates that some modules need improvement through better learning materials, exercises, and interactive activities."
    )

    return "\n".join(report)