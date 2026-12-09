#!/bin/bash

SRC="/home/rajendra/kind-cluster/pydevops-notes/examples/scripts"
DEST="/home/rajendra/kind-cluster/backups"

TODAY=$(date +%F_%H-%M-%S)
mkdir -p "$DEST" 

LINK_OPT=""
if [ -e "$DEST/latest" ]; then
    LINK_OPT="--link-dest=$DEST/latest"
fi
rsync -a --delete $LINK_OPT "$SRC" "$DEST/$TODAY/"

rm -f "$DEST/latest"
ln -s "$DEST/$TODAY" "$DEST/latest"

# rsync -a backups/2026-12-09_07-57-27/scripts/ ~/kind-cluster/pydevops-notes/examples/scripts/