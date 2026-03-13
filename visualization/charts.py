import matplotlib.pyplot as plt

def plot_scores(data):

    plt.figure()
    plt.bar(data["module"], data["avg_score"])

    plt.title("Average Score by Module")
    plt.xlabel("Module")
    plt.ylabel("Average Score")

    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.show()


def plot_completion(data):

    plt.figure()
    plt.bar(data["module"], data["completion_rate"])

    plt.title("Completion Rate by Module")
    plt.xlabel("Module")
    plt.ylabel("Completion Rate")

    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.show()


def plot_engagement(data):

    plt.figure()
    plt.bar(data["module"], data["engagement"])

    plt.title("Engagement Level by Module")
    plt.xlabel("Module")
    plt.ylabel("Engagement")

    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.show()