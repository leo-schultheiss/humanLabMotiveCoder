import argparse
import logging

import pandas as pd
import torch
from tqdm import tqdm


def tensor_to_winter_coding(coding: torch.Tensor):
    assert coding.shape == (4,), "Coding tensor must have shape (4,)"
    if coding[0] == 1:
        return "ach"
    if coding[1] == 1:
        return "aff"
    if coding[2] == 1:
        return "pow"
    if coding[3] == 1:
        return 'null'

    return "No prediction"


def load_setfit_model(model):
    from setfit import SetFitModel

    logging.getLogger("sentence_transformers").setLevel(logging.ERROR)

    return SetFitModel.from_pretrained(model)


def run_predictions(model, dataset):
    predictions = []
    probabilities = []

    for sentence in tqdm(dataset["sentence"]):
        probability = model.predict_proba(sentence)

        # create one-hot vector from probability at maximum probability
        prediction = torch.zeros(4)
        prediction[torch.argmax(probability)] = 1
        prediction = tensor_to_winter_coding(prediction)

        predictions.append(prediction)
        probabilities.append(probability.tolist())

    return predictions, probabilities


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Ingest Inquisit data into a csv file.")
    parser.add_argument("input_file", help="Path to the csv dataset.")
    parser.add_argument("--output_file", help="Path to the generated CSV file with predicted codings.",
                        default='dataset.csv')
    parser.add_argument("--model", help="Motive coding model", default="automatedMotiveCoder/setfit")
    parser.add_argument("--log-level", help="Log level (DEBUG, INFO, WARNING, ERROR, CRITICAL)", default='INFO')
    args = parser.parse_args()

    logging.basicConfig(level=args.log_level.upper())

    logging.info("Loading model")
    model = load_setfit_model(args.model)
    logging.info("Loading dataset")
    dataset = pd.read_csv(args.input_file, keep_default_na=False)

    logging.info("Running inference")
    predictions, probabilities = run_predictions(model, dataset)

    dataset["pred_coding"] = predictions
    # todo perhaps write proabability for each class into its own column
    dataset["probabilities"] = probabilities

    logging.info(f"Writing dataset with predictions to {args.output_file}")
    dataset.to_csv(args.output_file, index=False)


