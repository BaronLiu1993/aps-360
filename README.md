# Musical Instrument Family Classification

APS360 Final Project

This project uses a CNN to classify isolated musical notes as brass, guitar, reed or string. I compared a two-branch CNN with single-branch CNNs, logistic regression and a majority-class baseline. I also tested whether shortening notes during training improved performance.

## Requirements

I used Python 3.11.9, PyTorch 2.7.1 (CUDA 11.8) and an NVIDIA GTX 1080. Both notebooks require a CUDA-enabled GPU. The other Python packages are listed in `requirements.txt`.

## Data

- NSynth: 3,000 development notes and 669 test notes.
- University of Iowa: 48 original test notes and 12 additional cello notes.

The notebooks use 64 × 126 log-mel spectrograms. The CSV files in `data/` list the original samples and splits.

## Running the notebooks

Run the notebooks from the project folder.

1. Run `python download_data.py` to get the Iowa and cello recordings if you do not already have the combined `iowa_test_data.zip`.
2. Run the first three cells of `training.ipynb` to download and preprocess NSynth. If you already have the original `data/cache/` folder, use that instead. The raw audio fallback download can be about 24 GB.
3. Run all cells in `evaluation.ipynb` to reproduce the results using the included `results.zip` checkpoints.

For evaluation, the following files are needed:

```text
results.zip
iowa_test_data.zip
data/cache/nsynth_test.csv
data/cache/nsynth_test.npz
```

To train from scratch, use a separate copy of the project, remove `results/` and `data/cache/cv_runs_local/` if present, and run all cells in `training.ipynb`. Then run `evaluation.ipynb`. Training exports new checkpoints and results to `results.zip`. Keep a copy of the original ZIP if you want to reproduce the original scores.

The training notebook contains outputs from the original run (some saved paths use the old names). The cleaned code has not been retrained. GPU training can give slightly different results even with the same seed. Evaluation results are saved in `aps360_evaluation_results.zip`.

## Results

Accuracy (%) using the original checkpoints:

| Model | NSynth | Iowa | Cello | Combined Iowa |
|---|---:|---:|---:|---:|
| Majority | 23.92 | 25.00 | 0.00 | 20.00 |
| Logistic regression | 66.67 | 60.42 | 83.33 | 65.00 |
| Square CNN | 70.40 | 75.00 | 25.00 | 65.00 |
| Frequency CNN | 72.20 | 72.92 | 75.00 | 73.33 |
| Time CNN | 72.80 | 75.00 | 33.33 | 66.67 |
| Two-branch CNN | 84.60 | 72.92 | 100.00 | 78.33 |
| 40-epoch control | 82.96 | 75.00 | 100.00 | 80.00 |
| Augmented CNN | 84.30 | 75.00 | 75.00 | 75.00 |

Duration augmentation helped NSynth string recall but lowered cello accuracy compared with the 40-epoch control. NSynth and the original Iowa set were evaluated again after earlier experiments. The cello notes were new to the frozen models.

## Data sources

- [NSynth](https://magenta.withgoogle.com/datasets/nsynth) (CC BY 4.0)
- [NSynth Parquet mirror](https://huggingface.co/datasets/jg583/NSynth) (revision `5ba57c8114d9d4d7cf076c4cb3c8f508f105fca8`)
- [NSynth WAV mirror](https://huggingface.co/datasets/confit/nsynth)
- [University of Iowa Musical Instrument Samples](https://theremin.music.uiowa.edu/MIS.html)
- [Segmented Iowa guitar recordings](https://huggingface.co/datasets/sondalex/university-iowa-guitar-samples)

Raw Iowa recordings are not included in the public repository.
