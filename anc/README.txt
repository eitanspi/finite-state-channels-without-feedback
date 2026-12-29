Single-Letter Bounds for Finite-State Channels Without Feedback
Eitan Spivak and Haim H. Permuter

Offline verification from this directory (Python 3.10+, C++17 with
unsigned __int128 and threads). No third-party Python libraries needed.
Do not disable assertions. The entropy pass uses eight worker threads.

c++ -O3 -std=c++17 -pthread exact.cpp -o entropy
./entropy 24 > replay.txt
cmp replay.txt exact24.txt
python3 lower.py replay.txt
python3 upper.py test17.txt
python3 upper.py test19.txt

Expected results
* cmp reports no differences on all 4872 lines.
* Lower numerator 41134889951454238294016 over 2^76.
* Upper numerators 544492321475 and 544490548935 over 10^12.

For a faster partial check, python3 lower.py verifies the supplied sums
without recomputing the tree. The maximum in upper.py can alternatively
be evaluated with python3 certificate.py test19.txt (slow enumeration).
Both routines use the same rigorous integer logarithm enclosures.

Only the witness tables are needed, not the floating-point search.
The input table has a count followed by zero-based destination indices
for repeat and flip, and change probability in units of 2^-14.
The rounding rules and output test format are in calculation.txt (LaTeX notation).

Exact-capacity examples
-----------------------
python3 anc/certify_noisy_post.py verifies the cone inequalities for all
64 parameter intervals using exact integer and rational arithmetic.
python3 anc/check_post_examples.py verifies the two auxiliary binary
POST examples using rational intervals.
