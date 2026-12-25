#!/bin/bash
# Videos liegen im Zweig "videos", der immer nur aus EINEM Stand ohne Vergangenheit besteht.
# So wird der Speicher beim Loeschen wirklich frei.
#   ./videos.sh liste
#   ./videos.sh hochladen <name>        videos/<name>.mp4 in den Zweig legen
#   ./videos.sh loeschen <name> [...]   nur Videos, die seit ueber 2 Tagen auf TikTok veroeffentlicht sind
set -e; cd "$(dirname "$0")"
export GIT_INDEX_FILE="$(mktemp -u)"; trap 'rm -f "$GIT_INDEX_FILE"' EXIT
ALT=$(git ls-remote origin refs/heads/videos | cut -f1)
if [ -n "$ALT" ]; then git fetch -q --depth 1 origin videos; git read-tree "$ALT"; else git read-tree --empty; fi
was=$1; shift || true
case $was in
 liste) git ls-files; exit;;
 hochladen) for n in "$@"; do [ -s "videos/$n.mp4" ] || { echo "videos/$n.mp4 fehlt"; exit 1; }
   git update-index --add --cacheinfo "100644,$(git hash-object -w "videos/$n.mp4"),videos/$n.mp4"; done;;
 loeschen) for n in "$@"; do git ls-files --error-unmatch "videos/$n.mp4" >/dev/null; git update-index --force-remove "videos/$n.mp4"; done;;
 *) sed -n 2,7p "$0"; exit 1;;
esac
C=$(git commit-tree "$(git write-tree)" -m "Aktuelle Videos

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>")
git push -q --force-with-lease="refs/heads/videos:$ALT" origin "$C:refs/heads/videos"
echo "Im Zweig videos:"; git ls-files
