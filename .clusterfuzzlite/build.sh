#!/bin/bash -eu
# SPDX-FileCopyrightText: 2026 Bamidele Aly
# SPDX-License-Identifier: MIT
# ClusterFuzzLite build script: compile fuzz/fuzz_*.py harnesses into $OUT.

for harness in "$SRC"/bamidelealy/fuzz/fuzz_*.py; do
  fuzzer_name="$(basename "$harness" .py)"
  compile_python_fuzzer "$harness" \
    --paths "$SRC/bamidelealy:$SRC/bamidelealy/tools:$SRC/bamidelealy/scripts" \
    --add-data "$SRC/bamidelealy/tools:tools" \
    --add-data "$SRC/bamidelealy/scripts:scripts"
  if [ -d "$SRC/bamidelealy/fuzz/corpus" ]; then
    zip -j "$OUT/${fuzzer_name}_seed_corpus.zip" "$SRC"/bamidelealy/fuzz/corpus/*
  fi
done
