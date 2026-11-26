from src.experiment_runner import run_experiment


def main():
    run_experiment(
        max_items=1,
        runs_per_condition=1,
        reset_results=True
    )


if __name__ == "__main__":
    main()
