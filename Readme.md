This is a small working example of using Brehde et al.'s [automatedMotiveCoder](https://huggingface.co/automatedMotiveCoder/setfit).

The folder [notebooks](notebooks) contains a set of jupyter notebooks for running the automatedMotiveCoder on a set of sentences.

The package [humanLabMotiveCoder](humanLabMotiveCoder) contains scripts for ingesting [Inquisit Lab](https://www.millisecond.com/products/lab/academic) files into a csv file, and automatically coding them using the automatedMotiveCoder.

#### Roadmap
- [x] use automatedMotiveCoder for inference
- [ ] train setfit model for predicting human lab codings