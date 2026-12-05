# tiny-checkers-01

A checkers engine in 4 KB of Python for the make.fun tiny-checkers-01 gauntlet.

It plays through the env at MAKEFUN_ENV_URL and searches with alpha-beta,
a transposition table, killer and history move ordering, capture extension,
and a material + piece-square evaluation (man 100, king 170). The search
runs to a fixed node budget that grows as pieces leave the board (16k nodes
with 16+ pieces, 22k with 10-15, 32k with 9 or fewer), so it is fully
deterministic: no clock, no unseeded randomness. It speaks the env's
protocol exactly like the kit starter (POST /game, POST /move).
