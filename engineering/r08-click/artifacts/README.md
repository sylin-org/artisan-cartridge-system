# Exact r08 engineering archive

Ten binary segments preserve the complete 68-file archive, including source, tests, logs, STEP/STL exports and original PNG/WebP renders. From this directory run `python reconstruct.py`; no network dependencies are required. The script verifies each segment and the original SHA-256 plus ZIP integrity. Extract the reconstructed archive and follow its README. The exact r07 inputs are separately versioned under engineering/r07-transformation/artifacts. Earlier rejected binary poses overwritten during development are not recoverable; rejected source and checks are preserved.

This is experimental engineering evidence, not a validated manufacturing release.
