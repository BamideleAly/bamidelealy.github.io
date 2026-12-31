# SPDX-FileCopyrightText: 2026 Bamidele Aly
# SPDX-License-Identifier: MIT
# ClusterFuzzLite build image for bamidelealy.github.io (Python / Atheris).
# Pinned by digest for supply-chain reproducibility (AGENTS.md section 6.1).
FROM gcr.io/oss-fuzz-base/base-builder-python@sha256:14e5e4959046013b03dd824d214812310842f5850604970781c59c7bdcb4082a

COPY . $SRC/bamidelealy
WORKDIR $SRC/bamidelealy
COPY .clusterfuzzlite/build.sh $SRC/build.sh
