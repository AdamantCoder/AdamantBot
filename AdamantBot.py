import sys
from logging import exception
import traceback
from chess import *
from chess import BB_FILES
from chess.polyglot import *
import time
import math
import random
from collections import namedtuple

def die(e):
    with open("error.log", "a") as f:
        f.write(traceback.format_exc())
    sys.exit(1)

piece_value_open = [0, 82, 337, 365, 467, 1025, 0]
piece_value_end = [0, 94, 281, 297, 502, 936, 0]

pst_opening = [[],[0,   0,   0,   0,   0,   0,  0,   0,
     98, 134,  61,  95,  68, 126, 34, -11,
     -6,   7,  26,  31,  65,  56, 25, -20,
    -14,  13,   6,  21,  23,  12, 17, -23,
    -27,  -2,  -5,  12,  17,   6, 10, -25,
    -26,  -4,  -4, -10,   3,   3, 33, -12,
    -35,  -1, -20, -23, -15,  24, 38, -22,
      0,   0,   0,   0,   0,   0,  0,   0],
               [ -167, -89, -34, -49,  61, -97, -15, -107,
     -73, -41,  72,  36,  23,  62,   7,  -17,
     -47,  60,  37,  65,  84, 129,  73,   44,
      -9,  17,  19,  53,  37,  69,  18,   22,
     -13,   4,  16,  13,  28,  19,  21,   -8,
     -23,  -9,  12,  10,  19,  17,  25,  -16,
     -29, -53, -12,  -3,  -1,  18, -14,  -19,
    -105, -21, -58, -33, -17, -28, -19,  -23],
               [-29,   4, -82, -37, -25, -42,   7,  -8,
    -26,  16, -18, -13,  30,  59,  18, -47,
    -16,  37,  43,  40,  35,  50,  37,  -2,
     -4,   5,  19,  50,  37,  37,   7,  -2,
     -6,  13,  13,  26,  34,  12,  10,   4,
      0,  15,  15,  15,  14,  27,  18,  10,
      4,  15,  16,   0,   7,  21,  33,   1,
    -33,  -3, -14, -21, -13, -12, -39, -21],
               [32,  42,  32,  51, 63,  9,  31,  43,
     27,  32,  58,  62, 80, 67,  26,  44,
     -5,  19,  26,  36, 17, 45,  61,  16,
    -24, -11,   7,  26, 24, 35,  -8, -20,
    -36, -26, -12,  -1,  9, -7,   6, -23,
    -45, -25, -16, -17,  3,  0,  -5, -33,
    -44, -16, -20,  -9, -1, 11,  -6, -71,
    -19, -13,   1,  17, 16,  7, -37, -26],
               [-28,   0,  29,  12,  59,  44,  43,  45,
    -24, -39,  -5,   1, -16,  57,  28,  54,
    -13, -17,   7,   8,  29,  56,  47,  57,
    -27, -27, -16, -16,  -1,  17,  -2,   1,
     -9, -26,  -9, -10,  -2,  -4,   3,  -3,
    -14,   2, -11,  -2,  -5,   2,  14,   5,
    -35,  -8,  11,   2,   8,  15,  -3,   1,
     -1, -18,  -9,  10, -15, -25, -31, -50],
               [-65,  23,  16, -15, -56, -34,   2,  13,
     29,  -1, -20,  -7,  -8,  -4, -38, -29,
     -9,  24,   2, -16, -20,   6,  22, -22,
    -17, -20, -12, -27, -30, -25, -14, -36,
    -49,  -1, -27, -39, -46, -44, -33, -51,
    -14, -14, -22, -46, -44, -30, -15, -27,
      1,   7,  -8, -64, -43, -16,   9,   8,
    -15,  36,  12, -54,   8, -28,  24,  14]]
pst_endgame = [[],[0,   0,   0,   0,   0,   0,   0,   0,
    178, 173, 158, 134, 147, 132, 165, 187,
     94, 100,  85,  67,  56,  53,  82,  84,
     32,  24,  13,   5,  -2,   4,  17,  17,
     13,   9,  -3,  -7,  -7,  -8,   3,  -1,
      4,   7,  -6,   1,   0,  -5,  -1,  -8,
     13,   8,   8,  10,  13,   0,   2,  -7,
      0,   0,   0,   0,   0,   0,   0,   0],
               [ -58, -38, -13, -28, -31, -27, -63, -99,
    -25,  -8, -25,  -2,  -9, -25, -24, -52,
    -24, -20,  10,   9,  -1,  -9, -19, -41,
    -17,   3,  22,  22,  22,  11,   8, -18,
    -18,  -6,  16,  25,  16,  17,   4, -18,
    -23,  -3,  -1,  15,  10,  -3, -20, -22,
    -42, -20, -10,  -5,  -2, -20, -23, -44,
    -29, -51, -23, -15, -22, -18, -50, -64],
               [ -14, -21, -11,  -8, -7,  -9, -17, -24,
     -8,  -4,   7, -12, -3, -13,  -4, -14,
      2,  -8,   0,  -1, -2,   6,   0,   4,
     -3,   9,  12,   9, 14,  10,   3,   2,
     -6,   3,  13,  19,  7,  10,  -3,  -9,
    -12,  -3,   8,  10, 13,   3,  -7, -15,
    -14, -18,  -7,  -1,  4,  -9, -15, -27,
    -23,  -9, -23,  -5, -9, -16,  -5, -17],
               [13, 10, 18, 15, 12,  12,   8,   5,
    11, 13, 13, 11, -3,   3,   8,   3,
     7,  7,  7,  5,  4,  -3,  -5,  -3,
     4,  3, 13,  1,  2,   1,  -1,   2,
     3,  5,  8,  4, -5,  -6,  -8, -11,
    -4,  0, -5, -1, -7, -12,  -8, -16,
    -6, -6,  0,  2, -9,  -9, -11,  -3,
    -9,  2,  3, -1, -5, -13,   4, -20],
               [-9,  22,  22,  27,  27,  19,  10,  20,
    -17,  20,  32,  41,  58,  25,  30,   0,
    -20,   6,   9,  49,  47,  35,  19,   9,
      3,  22,  24,  45,  57,  40,  57,  36,
    -18,  28,  19,  47,  31,  34,  39,  23,
    -16, -27,  15,   6,   9,  17,  10,   5,
    -22, -23, -30, -16, -16, -23, -36, -32,
    -33, -28, -22, -43,  -5, -32, -20, -41],
               [-74, -35, -18, -18, -11,  15,   4, -17,
    -12,  17,  14,  17,  17,  38,  23,  11,
     10,  17,  23,  15,  20,  45,  44,  13,
     -8,  22,  24,  27,  26,  33,  26,   3,
    -18,  -4,  21,  24,  27,  23,   9, -11,
    -19,  -3,  11,  21,  23,  16,   7,  -9,
    -27, -11,   4,  13,  14,   4,  -5, -17,
    -53, -34, -21, -11, -28, -14, -24, -43
]]

BISHOP_PAIR_BONUS = 50
ISOLATED_PAWN_PENALTY = 15
DOUBLED_PAWN_PENALTY = 12
NO_PAWNS = -40
PASSED_PAWN_BONUS = [0, 10, 10, 16, 28, 46, 0, 0]
KNIGHT_ADJ = [-27, -19, -13, -6, 0, 6, 13, 19, 27]
ROOK_ADJ = [52, 38, 25, 13, 0, -13, -25, -38, -52]

piece_phase = (0,0,1,1,2,4)
MAX_PHASE = 24

MVA_LVV = ((),
(-1, 25, 15, 14, 7, 1),
(-1, 26, 17, 16, 8, 2),
(-1, 27, 19, 18, 9, 3),
(-1, 28, 21, 20, 10, 4),
(-1, 29, 23, 22, 11, 5),
(-1, 24, 13, 12, 6, 0))

ADJ_FILES = [0] * 64
for sq in range(64):
    file = square_file(sq)
    mask = 0
    if file > 0:
        mask |= BB_FILES[file - 1]
    if file < 7:
        mask |= BB_FILES[file + 1]
    ADJ_FILES[sq] = mask

FORWARD_MASK = [0] * 64
for sq in range(64):
    rank = square_rank(sq)
    mask = 0
    for r in range(rank + 1, 8):
        mask |= BB_RANKS[r]
    FORWARD_MASK[sq] = mask

FRONT_MASK = [0] * 64
for sq in range(64):
    file_mask = BB_FILES[square_file(sq)]
    FRONT_MASK[sq] = file_mask & FORWARD_MASK[sq]

BACKWARD_MASK = [0] * 64
for sq in range(64):
    rank = square_rank(sq)
    mask = 0
    for r in range(0, rank):
        mask |= BB_RANKS[r]
    BACKWARD_MASK[sq] = mask

BEHIND_MASK = [0] * 64
for sq in range(64):
    file_mask = BB_FILES[square_file(sq)]
    BEHIND_MASK[sq] = file_mask & BACKWARD_MASK[sq]

WHITE_PASSED_PAWN_MASK = [0] * 64
for sq in range(64):
    WHITE_PASSED_PAWN_MASK[sq] = FORWARD_MASK[sq] & (ADJ_FILES[sq] | BB_FILES[square_file(sq)])

BLACK_PASSED_PAWN_MASK = [0] * 64
for sq in range(64):
    BLACK_PASSED_PAWN_MASK[sq] = BACKWARD_MASK[sq] & (ADJ_FILES[sq] | BB_FILES[square_file(sq)])

pst_open = tuple(
    tuple(val + x for x in pst)
    for val, pst in zip(piece_value_open, pst_opening)
)
pst_end = tuple(
    tuple(val + x for x in pst)
    for val, pst in zip(piece_value_end, pst_endgame)
)
MATE = 2**15-1

TT_SIZE = 2**22
tt_key = [0]*TT_SIZE
tt_info = [0]*TT_SIZE
EXACT = 0
LOWER = 1
UPPER = 2
EIGHTBITSMASK    = (1 << 8)  - 1   # 0xFF
SIXBITSMASK      = (1 << 6)  - 1   # 0x3F
THREEBITSMASK    = (1 << 3)  - 1   # 0x07
TWOBITSMASK      = (1 << 2)  - 1   # 0x03
SIXTEENBITSMASK  = (1 << 16) - 1   # 0xFFFF
TENBITSMASK      = (1 << 10) - 1   # 0x3FF


board = Board()
nodes, iteration, ply_clock = 0, 0, 0

class TimeUp(Exception):
    pass

def new_game(pos):
    global board, ply_clock
    if pos != 'startpos':
        board = Board(pos)
    else:
        board = Board()

def getmove(wtime=100000, btime=100000, winc=1000, binc=1000):
    nodes = 0
    collisions, hits, cutoffs = 0, 0, 0
    if board.turn:
        time_left, inc = wtime, winc
    else:
        time_left, inc = btime, binc
    soft_bound = (float(time_left) * 0.03 + float(inc) * 0.7) / 1000
    hard_bound = (min((float(time_left) * 0.06 + float(inc) * 0.7), float(time_left) - 200)) / 1000
    now = time.time()

    def negamax(depth, alpha, beta, ply, in_pv, last_move=None):
        nonlocal nodes, collisions, hits, cutoffs, triangular_pv, killer_table, history_table, counter_table
        nodes += 1
        if ply != 0 and board.is_repetition(2):
            return 0, None
        zobrist = chess.polyglot.zobrist_hash(board)
        hash_idx = zobrist & (TT_SIZE-1)
        key = tt_key[hash_idx]
        posinfo = None
        hash_move = None
        if in_pv and ply < pv_length:
            hash_move = pv[ply]
        else:
            if key == zobrist:
                hits += 1
                # AGE 10 | FROMSQ 6 | TOSQ 6 | PROM 3 | SCORE 16 | FLAG 2 | DEPTH 8
                posinfo = tt_info[hash_idx]
                tt_depth = posinfo & EIGHTBITSMASK
                tt_fromsq = (posinfo >> 35) & SIXBITSMASK
                tt_tosq = (posinfo >> 29) & SIXBITSMASK
                tt_prom = (posinfo >> 26) & THREEBITSMASK
                if tt_prom == 0: tt_prom = None
                hash_move = board.find_move(tt_fromsq, tt_tosq, tt_prom)
                if tt_depth >= depth:
                    tt_flag = (posinfo >> 8) & TWOBITSMASK
                    tt_score = ((posinfo >> 10) & SIXTEENBITSMASK) - MATE if board.turn else MATE - (
                                (posinfo >> 10) & SIXTEENBITSMASK)
                    if (tt_flag == EXACT and (tt_score >= beta or tt_score < alpha)) or (tt_flag == LOWER and tt_score >= beta) or (
                            tt_flag == UPPER and tt_score < alpha):
                        cutoffs += 1
                        return tt_score, hash_move
            elif key != 0:
                collisions += 1

        if ply != 0:
            if board.is_fifty_moves() or board.is_insufficient_material() or board.is_stalemate():
                return 0, None
            if board.is_checkmate():
                return -MATE + ply, None
        if depth <= 0:
            if time.time() - now > hard_bound:
                for _ in range(ply):
                    unmake_move()
                raise TimeUp
            triangular_pv[ply].clear()
            return qsearch(alpha, beta, ply), None

        def get_moves():
            nonlocal quiet
            if hash_move:
                yield hash_move
            tacticals = [[] for _ in range(30)]
            killers = []
            quiets = []
            counter_move = None
            counter_move_cache = counter_table[counter_from][counter_to]
            for move in board.generate_legal_moves():
                if move == hash_move:
                    continue
                capture = board.piece_type_at(move.to_square)
                if capture:
                    if move.promotion:
                        tacticals[0].append(move)
                        continue
                    piece = board.piece_type_at(move.from_square)
                    tacticals[MVA_LVV[piece][capture]].append(move)
                    continue
                elif move.promotion == QUEEN:
                    tacticals[15].append(move)
                    continue
                elif move == killer_table[ply][0]:
                    killers.append(move)
                    continue
                elif move == killer_table[ply][1]:
                    killers.insert(0, move)
                    continue
                elif move == counter_move_cache:
                    counter_move = move
                quiets.append((history_table[move.from_square][move.to_square], move))
            for score in range(30):
                for move in tacticals[score]:
                    yield move
            quiet = True
            for move in killers:
                yield move
            if counter_move: yield counter_move
            quiets.sort(key=lambda x: x[0], reverse=True)
            for move_score, move in quiets:
                yield move

        best_score = -MATE - 1
        best_move = None
        flag = UPPER
        quiet = False
        counter_from, counter_to = 64, 64
        turn = board.turn
        if ply != 0:
            counter_from = last_move.from_square
            counter_to = last_move.to_square
        for move in get_moves():
            make_move(move)

            ########################LMR, CHECK AND PASSED PAWN EXTENSION>>>>##############################
            tosq = move.to_square
            if board.is_check() or (board.piece_type_at(tosq) == 1 and (((square_rank(tosq) == 6) and turn) or ((square_rank(tosq) == 1) and not turn))):
                score = -negamax(depth, -beta, -alpha, ply + 1, in_pv, move)[0]
            elif depth < 3 or not quiet:
                score = -negamax(depth - 1, -beta, -alpha, ply + 1, in_pv, move)[0]
            else:
                score = -negamax(depth - 2, -beta, -alpha, ply + 1, in_pv, move)[0]
                if score > alpha:
                    score = -negamax(depth - 1, -beta, -alpha, ply + 1, in_pv, move)[0]
            ########################<<<<LMR, CHECK AND PASSED PAWN EXTENSION##############################

            in_pv = False
            unmake_move()
            if score > best_score:
                best_score = score
                best_move = move
                if score > alpha:
                    if score >= beta:
                        flag = LOWER
                        if quiet:
                            if move not in killer_table[ply]:
                                killer_table[ply].append(move)
                                if len(killer_table[ply]) > 2: killer_table[ply].pop(0)
                            if ply != 0:
                                counter_table[counter_from][counter_to] = move
                            history_table[move.from_square][move.to_square] += depth ** 2
                        break
                    flag = EXACT
                    alpha = score
                    triangular_pv[ply] = [move]
                    triangular_pv[ply].extend(triangular_pv[ply + 1])
        if key:
            if posinfo:
                if tt_depth > depth:
                    return best_score, best_move
            else:
                colinfo = tt_info[hash_idx]
                if (((colinfo >> 41) & TENBITSMASK) == ply_clock) and ((colinfo & EIGHTBITSMASK) >= depth):
                    return best_score, best_move

        tt_key[hash_idx] = zobrist
        hash_score = best_score + MATE if board.turn else MATE - best_score
        promotion = best_move.promotion
        if not promotion: promotion = 0
        tt_info[hash_idx] = move_clock<<41 | best_move.from_square<<35 | best_move.to_square<<29 | promotion<<26 | hash_score<<10 | flag<<8 | depth
        return best_score, best_move

    def qsearch(alpha, beta, ply):
        nonlocal nodes
        nodes += 1
        if board.is_insufficient_material() or board.is_stalemate():
            return 0
        if board.is_checkmate():
            return -MATE + ply
        def get_caps():
            tacticals = [[] for _ in range(30)]
            for move in board.generate_legal_captures():
                if move.promotion:
                    if move.promotion == QUEEN:
                        yield move
                    continue
                capture = board.piece_type_at(move.to_square)
                if capture:
                    piece = board.piece_type_at(move.from_square)
                    tacticals[MVA_LVV[piece][capture]].append(move)
                else:
                    tacticals[26].append(move)
            for score in range(30):
                for move in tacticals[score]:
                    yield move

        best_score = evaluate()
        if best_score >= beta:
            return best_score
        if best_score > alpha:
            alpha = best_score
        for cap in get_caps():
            make_move(cap)
            score = -qsearch(-beta, -alpha, ply+1)
            unmake_move()
            if score > best_score:
                best_score = score
            if score > alpha:
                alpha = score
            if score >= beta:
                break
        return best_score

    ########################ITERATIVE DEEPENING>>>>##############################
    iteration = 1
    move_clock = board.fullmove_number
    pv = []
    pv_length = 0
    killer_table = [[None, None] for _ in range(30)]
    history_table = [[0]*64 for _ in range(64)]
    counter_table = [[None]*65 for _ in range(65)]
    counter_table[64][64] = None
    triangular_pv = [[], [], [], [], [], [], []]
    score, best_move = negamax(1, -MATE, MATE, 0, True)
    pv = [best_move]
    pv_length = 1
    print(f"info score cp {score} depth {1} nodes {nodes} pv {best_move}")
    while time.time() - now < soft_bound:
        iteration += 1

        ########################ASPIRATION WINDOWS>>>>##############################
        alpha, beta = score-25, score+25
        tries = 0
        try:
            while True:
                tries += 1
                triangular_pv = [[] for _ in range(iteration * 2 + 5)]
                score, move = negamax(iteration, alpha, beta, 0, True)
                if score <= alpha:
                    alpha -= 70 * tries * tries
                elif score >= beta:
                    beta += 70 * tries * tries
                else:
                    break
        except TimeUp:
            break
            ########################<<<<ASPIRATION WINDOWS##############################

        best_move = move
        pv = triangular_pv[0]
        pv_length = len(pv)
        print(f"info score cp {score} depth {iteration} nodes {nodes} pv {' '.join(map(str, pv))}")
        ########################<<<<ITERATIVE DEEPENING##############################

    make_move(best_move)
    return best_move



def evaluate():
    phase, open, end = eval_hist[-1][:]
    phase = max((phase * 256) // MAX_PHASE, 0)
    '''
    all = 0
    white_pieces, black_pieces = board.occupied_co[WHITE], board.occupied_co[BLACK]
    wpawns, wknights, wbishops, wrooks = white_pieces & board.pawns, white_pieces & board.knights, white_pieces & board.bishops, white_pieces & board.rooks
    bpawns, bknights, bbishops, brooks = black_pieces & board.pawns, black_pieces & board.knights, black_pieces & board.bishops, black_pieces & board.rooks
    if wbishops.bit_count() > 1: all += BISHOP_PAIR_BONUS
    if bbishops.bit_count() > 1: all -= BISHOP_PAIR_BONUS
    no_wpawns = wpawns.bit_count()
    no_bpawns = bpawns.bit_count()
    all += wknights.bit_count() * KNIGHT_ADJ[no_wpawns] + wrooks.bit_count() * ROOK_ADJ[no_wpawns]
    all -= bknights.bit_count() * KNIGHT_ADJ[no_bpawns] + brooks.bit_count() * ROOK_ADJ[no_bpawns]
    if no_wpawns == 0: all += NO_PAWNS
    if no_bpawns == 0: all -= NO_PAWNS
    '''
    all = 0
    white_pieces, black_pieces = board.occupied_co[WHITE], board.occupied_co[BLACK]
    wpawns, bpawns = white_pieces & board.pawns, black_pieces & board.pawns
    wrooks, brooks = white_pieces & board.rooks, black_pieces & board.rooks
    wqueens, bqueens = white_pieces & board.queens, black_pieces & board.queens

    temp = wpawns
    tarrasch = 0
    while temp:
        sq = (temp & -temp).bit_length() - 1
        file = square_file(sq)
        rank = square_rank(sq)
        temp &= temp - 1
        if not wpawns & ADJ_FILES[sq]:
            all -= ISOLATED_PAWN_PENALTY
        if temp & BB_FILES[file]:
            all -= DOUBLED_PAWN_PENALTY
        if not bpawns & WHITE_PASSED_PAWN_MASK[sq]:
            all += PASSED_PAWN_BONUS[rank]
            tarrasch |= BEHIND_MASK[sq]
    temp = bpawns
    while temp:
        sq = (temp & -temp).bit_length() - 1
        file = square_file(sq)
        temp &= temp - 1
        if not bpawns & ADJ_FILES[sq]:
            all += ISOLATED_PAWN_PENALTY
        if temp & BB_FILES[file]:
            all += DOUBLED_PAWN_PENALTY
        if not wpawns & BLACK_PASSED_PAWN_MASK[sq]:
            all -= PASSED_PAWN_BONUS[7 - square_rank(sq)]
            tarrasch |= FRONT_MASK[sq]
    temp = wrooks
    bkingsq = board.king(BLACK)
    bb_bking = BB_SQUARES[bkingsq]
    bkingzone = BB_KING_ATTACKS[bkingsq]
    while temp:
        sq = (temp & -temp).bit_length() - 1
        file_mask = BB_FILES[square_file(sq)]
        temp &= temp - 1
        doubled = bool(temp & file_mask)
        if not file_mask & wpawns:
            all += 17 if doubled else 10
            if file_mask & bkingzone:
                open += 25 if doubled else 10
                if file_mask & bb_bking: open += 22 if doubled else 10
            if not file_mask & bpawns:
                all += 19 if doubled else 10
        if file_mask & bqueens: all += 5
        if BB_SQUARES[sq] & tarrasch: end += 20
        if doubled: break
    temp = brooks
    wkingsq = board.king(WHITE)
    bb_wking = BB_SQUARES[wkingsq]
    wkingzone = BB_KING_ATTACKS[wkingsq]
    while temp:
        sq = (temp & -temp).bit_length() - 1
        file_mask = BB_FILES[square_file(sq)]
        temp &= temp - 1
        doubled = bool(temp & file_mask)
        if not file_mask & bpawns:
            all -= 17 if doubled else 10
            if file_mask & wkingzone:
                open -= 25 if doubled else 10
                if file_mask & bb_wking: open -= 22 if doubled else 10
            if not file_mask & wpawns:
                all -= 19 if doubled else 10
        if file_mask & wqueens: all -= 5
        if BB_SQUARES[sq] & tarrasch: end -= 20
        if doubled: break
    turn = board.turn
    open += 11 if turn else -11
    end += 5 if turn else -5
    evaluation = ((open * (256 - phase) + end * phase) >> 8) + all
    return evaluation if turn else -evaluation

def make_move(move):
    global eval_hist
    turn = board.turn
    phase = eval_hist[-1][0]
    open = eval_hist[-1][1]
    end = eval_hist[-1][2]
    to_sq = move.to_square
    from_sq = move.from_square
    piece = board.piece_type_at(from_sq)
    captured_ptype = board.piece_type_at(to_sq)
    if turn:
        if captured_ptype: #capture
            open += pst_open[captured_ptype][to_sq]
            end += pst_end[captured_ptype][to_sq]
            phase += piece_phase[captured_ptype]
        elif board.is_en_passant(move): #enpassant
            open += pst_open[PAWN][to_sq - 8]
            end += pst_end[PAWN][to_sq - 8]
        to_sq_mirrored = square_mirror(to_sq)
        from_sq_mirrored = square_mirror(from_sq)
        promotion = move.promotion
        if promotion:
            open += pst_open[promotion][to_sq_mirrored] - pst_open[PAWN][from_sq_mirrored]
            end += pst_end[promotion][to_sq_mirrored] - pst_end[PAWN][from_sq_mirrored]
            phase -= piece_phase[promotion]
        else:
            open += pst_open[piece][to_sq_mirrored] - pst_open[piece][from_sq_mirrored]
            end += pst_end[piece][to_sq_mirrored] - pst_end[piece][from_sq_mirrored]
            if board.is_kingside_castling(move):
                open += pst_open[ROOK][61] - pst_open[ROOK][63]
                end += pst_end[ROOK][61] - pst_end[ROOK][63]
            elif board.is_queenside_castling(move):
                open += pst_open[ROOK][59] - pst_open[ROOK][56]
                end += pst_end[ROOK][59] - pst_end[ROOK][56]
    else:
        to_sq_mirrored = square_mirror(to_sq)
        if captured_ptype:
            open -= pst_open[captured_ptype][to_sq_mirrored]
            end -= pst_end[captured_ptype][to_sq_mirrored]
            phase += piece_phase[captured_ptype]
        elif board.is_en_passant(move):
            open -= pst_open[PAWN][to_sq_mirrored - 8]
            end -= pst_end[PAWN][to_sq_mirrored - 8]
        promotion = move.promotion
        if promotion:
            open -= pst_open[promotion][to_sq] - pst_open[PAWN][from_sq]
            end -= pst_end[promotion][to_sq] - pst_end[PAWN][from_sq]
            phase -= piece_phase[promotion]
        else:
            open -= pst_open[piece][to_sq] - pst_open[piece][from_sq]
            end -= pst_end[piece][to_sq] - pst_end[piece][from_sq]
            if board.is_kingside_castling(move):
                open -= pst_open[ROOK][61] - pst_open[ROOK][63]
                end -= pst_end[ROOK][61] - pst_end[ROOK][63]
            elif board.is_queenside_castling(move):
                open -= pst_open[ROOK][59] - pst_open[ROOK][56]
                end -= pst_end[ROOK][59] - pst_end[ROOK][56]
    eval_hist.append((phase, open, end))
    board.push(move)

def unmake_move():
    global eval_hist
    eval_hist.pop()
    board.pop()
'''
new_game('startpos')
eval_hist = [(0, 0, 0)]
while True:
    now = time.time()
    move = getmove()
    print(board)
    print(time.time() - now)
    make_move(Move.from_uci(input()))
    print(board)
'''

while True:
    try:
        line = sys.stdin.readline().strip()
        if not line:
            continue

        words = line.split()

        if words[0] == "uci":
            print("id name AdamantBot")
            print("id author Adam")
            print('option name Move Overhead type spin default 10 min 0 max 5000')
            print('option name Hash type spin default 16 min 1 max 1024')
            print('option name Threads type spin default 1 min 1 max 128')

            print('option name Ponder type check default false')
            print('option name SyzygyPath type string default ""')
            print('option name UCI_ShowWDL type check default false')

            print("uciok")
            sys.stdout.flush()

        elif words[0] == "isready":
            print("readyok")
            sys.stdout.flush()

        elif words[0] == "setoption":
            # Ignore all options
            sys.stdout.flush()
            continue

        elif words[0] == "ucinewgame":
            eval_hist = [(0, 0, 0)]
            tt_key = [0] * TT_SIZE
            tt_info = [0] * TT_SIZE
            new_game("startpos")
            sys.stdout.flush()

        elif words[0] == "position":
            if words[1] == "startpos":
                new_game("startpos")
                eval_hist = [(0, 0, 0)]
                if "moves" in words:
                    idx = words.index("moves")
                    for mv in words[idx+1:]:
                        make_move(Move.from_uci(mv))
            else:
                # FEN
                fen = " ".join(words[2:8])
                new_game(fen)
                if "moves" in words:
                    idx = words.index("moves")
                    for mv in words[idx+1:]:
                        make_move(Move.from_uci(mv))
            sys.stdout.flush()

        elif words[0] == "go":
            if "movetime" in words:
                mt = int(words[words.index("movetime")+1])
                best_move = getmove(mt, mt, 0, 0)
            else:
                wtime = int(words[words.index("wtime")+1])
                btime = int(words[words.index("btime")+1])
                winc = int(words[words.index("winc")+1]) if "winc" in words else 0
                binc = int(words[words.index("binc")+1]) if "binc" in words else 0
                best_move = getmove(wtime, btime, winc, binc)
            print(f"bestmove {best_move}")
            sys.stdout.flush()

        elif words[0] == "stop":
            # MUST output the current best move — safest default:
            print("bestmove 0000")
            sys.stdout.flush()

        elif words[0] == "quit":
            break

    except Exception as e:
        die(e)
