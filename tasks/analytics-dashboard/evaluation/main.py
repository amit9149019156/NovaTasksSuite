import argparse


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--agent_workspace", default=".")
    parser.parse_args()
    # placeholder evaluator for analytics-dashboard
    return True


if __name__ == "__main__":
    main()
