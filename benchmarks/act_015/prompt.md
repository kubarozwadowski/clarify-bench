# Build a deterministic leaderboard

Implement `rank_players(scores)` in `project/implementation.py`.

Input records have unique id strings and integer score. Sort descending score and ascending id. Return records with exactly id, score, rank. Use competition ranking: equal scores share a rank and the next rank skips places (1,1,3).

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
