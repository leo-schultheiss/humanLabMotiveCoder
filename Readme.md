This is a small working example of using Brehde et al.'s [automatedMotiveCoder](https://huggingface.co/automatedMotiveCoder/setfit).

The folder [notebooks](notebooks) contains a set of jupyter notebooks for running the automatedMotiveCoder on a set of sentences.

The package [humanLabMotiveCoder](humanLabMotiveCoder) contains scripts for ingesting [Inquisit Lab](https://www.millisecond.com/products/lab/academic) files into a csv file, and automatically coding them using the automatedMotiveCoder.

# How to use

## Dataset from Inquisit files

To create a CSV dataset from coded Inquisit files use 

```shell
python -m humanLabMotiveCoder.inquisitIngest inquisit_files --output_file dataset.csv
```

## Inference on dataset 

To run inference on a CSV dataset of sentences using the automatedMotiveCoder, use

```shell
python -m humanLabMotiveCoder.coder dataset.csv
```

# Roadmap
- [x] use automatedMotiveCoder for inference
- [ ] train setfit model for predicting human lab codings