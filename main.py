from analytics.analyzer import load_data, detect_weak_modules, detect_dropoff, detect_low_engagement
from agent.sequencing_agent import check_prerequisites, generate_improvement_suggestions
from report.report_generator import generate_report

# Load dataset
data = load_data("data/course_data.csv")

# Run analytics
weak_modules = detect_weak_modules(data)
dropoff_modules = detect_dropoff(data)
low_engagement_modules = detect_low_engagement(data)

# Run sequencing agent
sequence_suggestions = check_prerequisites(data)
improvement_suggestions = generate_improvement_suggestions(data)

print("\n===== COURSE ANALYTICS REPORT =====\n")

print("Weak Modules (Low Scores):")
print(weak_modules["module"])

print("\nModules with Drop-off (Low Completion Rate):")
print(dropoff_modules["module"])

print("\nModules with Low Engagement:")
print(low_engagement_modules["module"])

print("\n===== SEQUENCING RECOMMENDATIONS =====\n")

if sequence_suggestions:
    for s in sequence_suggestions:
        print("-", s)
else:
    print("Module sequence is correct")

print("\n===== IMPROVEMENT SUGGESTIONS =====\n")

for s in improvement_suggestions:
    print("-", s)
    report = generate_report(
    weak_modules,
    dropoff_modules,
    low_engagement_modules,
    improvement_suggestions
)

print(report)