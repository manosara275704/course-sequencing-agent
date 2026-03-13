def check_prerequisites(data):

    suggestions = []

    modules = list(data["module"])

    for i, row in data.iterrows():

        prerequisite = row["prerequisite"]

        # Skip if no prerequisite
        if prerequisite == "None":
            continue

        # Check if prerequisite exists in module list
        if prerequisite in modules:

            if modules.index(prerequisite) > modules.index(row["module"]):

                suggestions.append(
                    f"Move '{prerequisite}' before '{row['module']}'"
                )

    return suggestions


def generate_improvement_suggestions(data):

    suggestions = []

    for i, row in data.iterrows():

        if row["avg_score"] < 60:
            suggestions.append(
                f"Improve learning material for '{row['module']}'"
            )

        if row["completion_rate"] < 60:
            suggestions.append(
                f"Add practice exercises for '{row['module']}'"
            )

        if row["engagement"] < 60:
            suggestions.append(
                f"Add interactive activities for '{row['module']}'"
            )

    return suggestions