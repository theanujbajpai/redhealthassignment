# main.py

import argparse
import json
from engine import allocate_discounts

def main():
    parser = argparse.ArgumentParser(description="Discount Allocation Engine")
    parser.add_argument("input_file", type=str, help="Input JSON file path")
    parser.add_argument("output_file", type=str, help="Output JSON file path")
    args = parser.parse_args()

    with open(args.input_file, "r") as infile:
        input_data = json.load(infile)

    allocation = allocate_discounts(input_data["siteKitty"], input_data["salesAgents"])

    with open(args.output_file, "w") as outfile:
        json.dump(allocation, outfile, indent=2)

    print(f"Discount allocation completed. Results saved to {args.output_file}")

if __name__ == "__main__":
    main()
