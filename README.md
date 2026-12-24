# Nixstar

Install the pinned [Northstar release](https://github.com/R2Northstar/Northstar/releases) on x86_64 Linux with Nix flakes. Steam manages Proton.

1. Launch Titanfall 2 once through Steam and close it.
2. Run `nix run .` to preview changes in `~/.local/share/Steam/steamapps/common/Titanfall2`.
3. Run `nix run . -- --apply` to install. For another library use `nix run . -- --apply "/path/to/Titanfall2"`. Omit --apply for a preview.
4. In Steam open Titanfall 2 → Properties → General and set Launch Options to `%command% -northstar`. Remove the flag for vanilla play.

## Switching Proton versions

Close the game. Under Properties → Compatibility, enable the compatibility tool override and select an installed build such as Proton 10, Experimental or GE-Proton. Launch through Steam with the same launch options. Northstar lives in the game folder and the installer never selects a Proton binary or edits a Wine prefix. Switching builds requires no Northstar reinstall. Game and EA App compatibility can vary by build. See the [Linux guide](https://docs.northstar.tf/Wiki/steamdeck-and-linux/installing-on-steamdeck-and-linux/).

## Updates

Run `nix run .#update` from this folder to check GitHub for the latest stable release. For a new version, Nix checks the ZIP against the published SHA-256 and builds it before the updater replaces the pin in flake.nix. The command then previews game changes. Pass an optional game directory after `--`. Run `nix run . -- --apply` separately to install. Run `nix build .#northstar` to extract the release alone. Preview before applying. Replaced files are backed up under nixstar-backup.* inside the game folder. Extra files, including custom mods and obsolete files, remain in place.

## Mods and graphical front end

Run `nix run .#gui` to open [FlightCore](https://docs.northstar.tf/Wiki/installing-northstar/northstar-installers/flightcore-guide/). If prompted, select the same Titanfall2 folder used by the installer, normally `~/.local/share/Steam/steamapps/common/Titanfall2`. Browse online mods and manage installed mods there. Close the game before making changes.

Use the flake for Northstar updates to keep the installed version aligned with flake.nix. FlightCore can also update Northstar independently, which can put it ahead of the pin. Mods managed in FlightCore are local to the game installation and are not pinned by this flake. The installer leaves extra files alone, but can replace files at paths shipped by Northstar.

Launch from Steam with `%command% -northstar` to use the Proton version selected in Steam.
