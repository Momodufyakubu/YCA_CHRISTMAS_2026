#!/data/data/com.termux/files/usr/bin/bash
set -e

PROJECT="$HOME/YCA_CHRISTMAS_2026"
SHARED="$HOME/storage/shared/YCA_CHRISTMAS_2026"

mkdir -p "$SHARED"/{assets,scenes,audio,exports/mp4,exports/gif}

# Bring assets added through the phone file manager into the master project.
for folder in logo backgrounds illustrations icons fonts; do
    mkdir -p "$PROJECT/assets/$folder"
    mkdir -p "$SHARED/assets/$folder"
    cp -an "$SHARED/assets/$folder/." "$PROJECT/assets/$folder/" 2>/dev/null || true
done

# Copy completed exports to accessible phone storage.
mkdir -p "$SHARED/exports/mp4" "$SHARED/exports/gif"
cp -au "$PROJECT/exports/mp4/." "$SHARED/exports/mp4/" 2>/dev/null || true
cp -au "$PROJECT/exports/gif/." "$SHARED/exports/gif/" 2>/dev/null || true

echo "Synchronisation completed."
echo "Master: $PROJECT"
echo "Phone:  $SHARED"
