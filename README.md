# Stockfish vs LC0

This code runs a chess game between two chess engines. The examples used in this repo are [Stockfish](https://github.com/official-stockfish/Stockfish) and [Leela Chess Zero](https://github.com/LeelaChessZero/lc0). The engines should be built and referenced in the Python code before running.

## Installation

To run this code, you need to install the `chess` package:

```bash
pip install chess
```

## Usage

Run the code with:

```bash
python main.py
```

The game will be saved as a `.pgn` file in the root directory. The engines start at a book position randomly selected from a list of famous openings. The default time format is rapid (10 min + 0).

## Requirements

- Python 3.x
- `python-chess` package
- Stockfish engine binary
- Leela Chess Zero engine binary

Make sure to update the engine paths in the code to point to your local engine installations.