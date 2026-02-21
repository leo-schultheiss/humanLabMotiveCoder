import argparse
import glob
from logging import log, INFO, DEBUG
import os

def human_lab_to_winter_code(human_lab_code):
    if human_lab_code in ['CA', 'SA', 'AT']:
        return 'aff'
    elif human_lab_code in ['CYN', 'NRA', 'DLG']:
        return 'null'
    elif human_lab_code == 'sexgoal':
        return 'null'
    elif human_lab_code in ['ach', 'pow', 'null']:
        return human_lab_code
    else:
        raise ValueError(f"Unknown code: {human_lab_code}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Ingest Inquisit data into a csv file.")
    parser.add_argument("input_path", help="Path to the Inquisit data files (.dat or iqdat).")
    parser.add_argument("--output_file", help="Path to the generated CSV file.", default='output.csv')
    parser.add_argument("--log-level", help="Log level (DEBUG, INFO, WARNING, ERROR, CRITICAL)", default='INFO')
    args = parser.parse_args()

    log(INFO, f"Ingesting data from {args.input_path} into {args.output_file}.")

    if os.path.isdir(args.input_path):
        inquisit_files = [ args.input_path ]
    elif os.path.isfile(args.input_path):
        inquisit_files = glob.glob(os.path.join(args.input_path, "*.(iq)?dat"), recursive=True)
    else:
        raise argparse.ArgumentError(f"Invalid input path: {args.input_path}")

    log(DEBUG, f"found {inquisit_files}")