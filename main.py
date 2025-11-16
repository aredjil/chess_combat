import chess
import chess.engine
from datetime import datetime
import chess.pgn
import time
import random

# Add the path for the engines in your local machine 
# If you build the project somewhere, just copy the excutable to /usr/bin 

STOCKFISH_PATH = "/usr/bin/stockfish" # Stockfish path 
LC0_PATH = "/usr/bin/lc0" #LC0 path 
WEIGHTS_PATH = "t3-512x15x16h-distill-swa-2767500.pb.gz"
# These lines just loads the engines and the weights of LC0 
engine_sf = chess.engine.SimpleEngine.popen_uci([STOCKFISH_PATH])
engine_lc0 = chess.engine.SimpleEngine.popen_uci([
    LC0_PATH,
    "--weights=" + WEIGHTS_PATH,
    "--backend=blas"
])

# Set the number of games to be played 
NUM_GAMES = 1
# The name of the file where the games will be saved 
pgn_file = open("lc0_games.pgn", "a", buffering=1)

# A number of openings that will be chossen randomly as a starting position 
openings = [
    ["e4", "e5", "Nf3", "Nc6", "Bb5"],                     # Ruy Lopez
    ["e4", "c5"],                                         # Sicilian Defense
    ["d4", "d5", "c4"],                                   # Queen's Gambit
    ["e4", "e6"],                                         # French Defense
    ["d4", "Nf6", "c4", "g6"],                            # King's Indian Defense
    ["e4", "c6"],                                         # Caro-Kann
    ["e4", "e5", "Nf3", "Nc6", "Bc4", "Bc5"],             # Italian Game
    ["d4", "d5", "Nf3", "Nf6", "c4", "c6"],               # Slav Defense
    ["e4", "d6", "d4", "Nf6", "Nc3", "Nbd7"],             # Pirc Defense
    ["c4", "e5"],                                         # English Opening

    # Additional openings
    ["e4", "e5", "Nf3", "Nc6", "Bc4", "Nf6"],             # Two Knights Defense
    ["e4", "c5", "Nf3", "d6", "d4", "cxd4", "Nxd4", "Nf6"], # Sicilian, Classical
    ["d4", "d5", "c4", "e6", "Nc3", "Nf6"],               # Queen's Gambit Declined
    ["d4", "Nf6", "c4", "e6", "Nf3", "d5"],               # Closed Game
    ["e4", "c5", "Nf3", "Nc6", "d4", "cxd4", "Nxd4"],    # Open Sicilian
    ["e4", "c5", "Nf3", "Nc6", "Bb5"],                    # Rossolimo Attack
    ["e4", "e5", "Nf3", "Nc6", "d4"],                     # Scotch Game
    ["d4", "Nf6", "c4", "g6", "Nc3", "Bg7", "e4"],        # Classical King's Indian
    ["d4", "Nf6", "c4", "e6", "Nf3", "b6"],               # Queen's Indian Defense
    ["c4", "Nf6", "Nc3", "e6", "Nf3", "d5"]               # English, symmetrical
]

# Starting the main loop 
for game_index in range(NUM_GAMES):
    # Choose an opening randomly from the avilable openings 
    opening_moves = random.choice(openings)
    # Intiate the board 
    board = chess.Board()
    # Fix the time for each engine 
    white_time = 10 * 60  
    black_time = 10 * 60
    game = chess.pgn.Game()
    # Randomly assign the sides for the engines 
    if random.random() < 0.5:
        white_engine, black_engine = engine_sf, engine_lc0
        game.headers["White"] = "Stockfish"
        game.headers["Black"] = "LC0"
    else:
        white_engine, black_engine = engine_lc0, engine_sf
        game.headers["White"] = "LC0"
        game.headers["Black"] = "Stockfish"

    game.headers["Event"] = f"Game {game_index+1}"
    game.headers["Site"] = "Bellou's laptop"
    game.headers["Round"] = str(game_index+1)
    game.headers["Date"] = datetime.now().strftime("%Y.%m.%d")
    node = game

    move_number = 1
    for san_move in opening_moves:
        move = board.parse_san(san_move)
        board.push(move)
        node = node.add_variation(move)
        move_number += 1

    while not board.is_game_over() and move_number <= 100:
        start = time.time()
        if board.turn == chess.WHITE:
            result = white_engine.play(board, chess.engine.Limit(white_clock=white_time, black_clock=black_time))
            white_time -= time.time() - start
            white_time = max(0, white_time)
        else:
            result = black_engine.play(board, chess.engine.Limit(white_clock=white_time, black_clock=black_time))
            black_time -= time.time() - start
            black_time = max(0, black_time)

        move = result.move
        print(f"White time left: {int(white_time//60)}:{int(white_time%60):02d}")
        print(f"Black time left: {int(black_time//60)}:{int(black_time%60):02d}")
        print(f"Game {game_index+1} - Move {move_number}: {board.san(move)}")
        board.push(move)
        node = node.add_variation(move)
        move_number += 1

    print(f"Game {game_index+1} over: {board.result()}")
    game.headers["Result"] = board.result()
    exporter = chess.pgn.FileExporter(pgn_file)
    game.accept(exporter)
pgn_file.close()

engine_sf.quit()
engine_lc0.quit()