## Hybrid Search combines classic keyword search with meaning search:

> Score every chunk using Vector Similarity (your existing cosine similarity).

> Score every chunk using Keyword Matching (e.g., BM25—or to start from scratch, counting how many question words appear in the chunk).

> Merge & Rank the two score lists into one combined ranking.

## Reciprocal Rank Fusion:

The cleanest industry-standard way to merge two rankings (without worrying about cosine scores being 0.0–1.0 while BM25 scores might be 0.0–12.0) is Reciprocal Rank Fusion (RRF).

> Instead of adding the raw scores together, RRF only looks at each chunk's rank position (1st, 2nd, 3rd...) in each list.

> For each list, a chunk gets a score of: 1 / (k + rank) (where k is a smoothing constant, usually 60).

> Add the two RRF scores together for every chunk, and sort highest to lowest.
