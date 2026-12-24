# Nixstar

Install the pinned [Northstar release](https://github.com/R2Northstar/Northstar/releases) on x86_64 Linux with Nix flakes. Steam manages Proton.

1. Launch Titanfall 2 once through Steam and close it.
2. Run `nix run .` to preview changes in `~/.local/share/Steam/steamapps/common/Titanfall2`.
3. Run `nix run . -- --apply` to install. For another library use `nix run . -- --apply "/path/to/Titanfall2"`. Omit --apply for a preview.
4. In Steam open Titanfall 2 → Properties → General and set Launch Options to `%command% -northstar`. Remove the flag for vanilla play.

## Switching Proton versions

Close the game. Under Properties → Compatibility, enable the compatibility tool override and select an installed build such as Proton 10, Experimental or GE-Proton. Launch through Steam with the same launch options. Northstar lives in the game folder and the installer never selects a Proton binary or edits a Wine prefix. Switching builds requires no Northstar reinstall. Game and EA App compatibility can vary by build. See the [Linux guide](https://docs.northstar.tf/Wiki/steamdeck-and-linux/installing-on-steamdeck-and-linux/).

## Updates

Change version and hash in flake.nix for new releases. Run `nix build .#northstar` to extract the release alone. Preview before applying. Replaced files are backed up under nixstar-backup.* inside the game folder. Extra files, including custom mods and obsolete files, remain in place.
