import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import argparse

def main():
    print("🚀 CLI started...")

    parser = argparse.ArgumentParser()

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    print("\n=== Order Request Summary ===")
    print(vars(args))


if __name__ == "__main__":
    main()