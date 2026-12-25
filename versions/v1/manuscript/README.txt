Rebuild note.pdf from this directory with Tectonic 0.17.0

    SOURCE_DATE_EPOCH=1797724800 tectonic --untrusted note.tex

Run the finite checks with Python 3.9 or later

    python3 check.py

At k = 60 the program counts 41,664 triples, including 39,711 active
triples. The minimum number of witnesses is 61. Every one of the 67
omitted edges is a witness for at least one triple with exactly 61.
Of the 20,475 four-edge graphs on eight labelled vertices, precisely
the 105 matchings have no three-vertex cover spanning at most one edge.

Theorem 1 proves the maximum and characterizes all maximizers for
every integer k >= 60. The Lean theorem mutual_four_exact linked in
the note proves the maximum, including attainment. The classification
is a written proof.

Copyright 2026 Haobo Ma and Wenlin Zhang. CC BY 4.0.
https://creativecommons.org/licenses/by/4.0/
