#!/usr/bin/env bash
set -euo pipefail

VERSION=${1:-"v1.0.0"}
MAIN_BRANCH=${2:-"main"}

echo "Tagging release ${VERSION} on branch ${MAIN_BRANCH}..."

git fetch origin || true
git checkout ${MAIN_BRANCH}
git pull --rebase origin ${MAIN_BRANCH} || true

git tag -a ${VERSION} -m "Release ${VERSION}"
git push origin ${VERSION}

echo "Done. Create a GitHub release from tag ${VERSION} in the web UI if desired."
