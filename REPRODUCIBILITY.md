# Reproducibility

- Run `python3 verification/src/replay.py` for exact finite checks of the block, ratio and visit-bound arithmetic.
- Run `python3 -I scripts/verify_repository.py` to verify the SHA-256 ledger, file inventory and text privacy scan.
- Build the paper following [paper/BUILD.md](paper/BUILD.md).
- Open the extracted `index.html` from [the explorer ZIP](visualization/construction-explorer.zip) in a browser. The explorer needs no server, package installation or network access.
- Read the [core proof](proof/PROBLEM_AND_PROOF.md) and [supplement](proof/SUPPLEMENT.md) to check the analytic claims for all times.
