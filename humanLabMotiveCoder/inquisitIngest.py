import argparse
import glob
import logging
import os
import re

import pandas as pd

from humanLabMotiveCoder.codings import human_lab_to_winter_code


def read_coding_file(path):
    df = pd.read_csv(path, sep="\t", header=0)
    df = df[df["response"] != '0']
    coded_units = df["response"].tolist()

    sentence_code_pairings = []

    for unit in coded_units:
        sentences = unit.split('.')
        for sentence in sentences:
            if sentence.strip() == '':
                continue

            if '=' in sentence:
                for match in re.finditer(r"([^=]+?)=([A-Za-z]+\d*)", sentence):
                    text = match.group(1).strip()
                    code = match.group(2)
                    if code[-1].isnumeric():
                        code, number = code[:-1], int(code[-1])
                    else:
                        number = None
                    if text:
                        sentence_code_pairings.append((text, code, number))
            else:
                sentence_code_pairings.append((sentence.strip(), 'null', None))

    codings = pd.DataFrame(
        {
            "sentence": [pair[0] for pair in sentence_code_pairings],
            "human_lab_code": [pair[1] for pair in sentence_code_pairings],
            "human_lab_number": [pair[2] for pair in sentence_code_pairings],
            "winter_code": [human_lab_to_winter_code(pair[1]) for pair in sentence_code_pairings],
            "filename": path,
        }
    )
    return codings


def ingest_files(files: list, output_file: str):
    dataset_df = pd.DataFrame()

    for path in files:
        logging.debug(f"processing {path}")
        coding_df = read_coding_file(path)
        dataset_df = pd.concat([dataset_df, coding_df], ignore_index=True)
    logging.info(f"Writing dataset to {output_file}")
    dataset_df.to_csv(output_file, index=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Ingest Inquisit data into a csv file.")
    parser.add_argument("input_path", help="Path to the Inquisit data files (.dat or iqdat).")
    parser.add_argument("--output_file", help="Path to the generated CSV file.", default='output.csv')
    parser.add_argument("--log-level", help="Log level (DEBUG, INFO, WARNING, ERROR, CRITICAL)", default='INFO')
    args = parser.parse_args()

    logging.basicConfig(level=args.log_level.upper())

    logging.info(f"Ingesting data from {args.input_path} into {args.output_file}.")

    if os.path.isdir(args.input_path):
        inquisit_files = glob.glob(os.path.join(args.input_path, "*.*dat"), recursive=True)
    elif os.path.isfile(args.input_path):
        inquisit_files = [args.input_path]
    else:
        raise argparse.ArgumentError(f"Invalid input path: {args.input_path}")

    logging.debug(f"found {len(inquisit_files)} file(s)")

    ingest_files(inquisit_files, args.output_file)
