usage() {
  echo "Usage: nixstar [--apply] [Titanfall2-directory]"
}
apply=false
case ${1:-} in
  --apply) apply=true; shift ;;
  -h|--help) usage; exit 0 ;;
esac
if (( $# > 1 )); then usage >&2; exit 2; fi
game=${1:-"$HOME/.local/share/Steam/steamapps/common/Titanfall2"}
if [[ ! -f "$game/Titanfall2.exe" ]]; then
  echo "Missing Titanfall2.exe in $game" >&2
  exit 1
fi

game=$(realpath -- "$game")
options=(-rci "--chmod=Du+rwx,Fu+rw")
if "$apply"; then
  backup=$(mktemp -d "$game/nixstar-backup.XXXXXXXX")
  echo "Backup directory: $backup"
  options+=(--backup --backup-dir="$backup")
else
  echo "Preview for $game (use --apply to install)"
  options+=(--dry-run)
fi
rsync "${options[@]}" "$sourceDir/" "$game/"
