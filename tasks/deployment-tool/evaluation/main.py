import argparse


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--agent_workspace", default=".")
    parser.parse_args()
    # placeholder evaluator for deployment-tool
    return True


if __name__ == "__main__":
    main()
