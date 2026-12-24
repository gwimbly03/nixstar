{
  description = "Nixstar – Northstar for Titanfall 2 on Steam";
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";

  outputs = { nixpkgs, ... }:
    let
      system = "x86_64-linux";
      pkgs = nixpkgs.legacyPackages.${system};
      version = "1.31.16";
      archive = pkgs.fetchurl {
        url = "https://github.com/R2Northstar/Northstar/releases/download/v${version}/Northstar.release.v${version}.zip";
        hash = "sha256-5JGtIys1quTFkE7FjZAK6bMIoHzHqcUBb2YqtQj9HeA=";
      };
      northstar = pkgs.runCommand "northstar-${version}" {
        nativeBuildInputs = [ pkgs.unzip ];
      } ''
        unzip -q ${archive} -d "$out"
        test -f "$out/NorthstarLauncher.exe"
        test -f "$out/R2Northstar/Northstar.dll"
      '';
      installer = pkgs.writeShellApplication {
        name = "nixstar";
        runtimeInputs = [ pkgs.coreutils pkgs.rsync ];
        text = ''
          sourceDir=${northstar}
          echo "Northstar ${version}"
          ${builtins.readFile ./install.sh}
        '';
      };
    in {
      packages.${system} = {
        inherit northstar;
        default = installer;
        gui = pkgs.flightcore;
        update = pkgs.writeShellApplication {
          name = "update";
          runtimeInputs = [ pkgs.curl pkgs.python3 ];
          text = ''exec python3 ${./update.py} "$@"'';
        };
      };
      apps.${system}.default = {
        type = "app";
        program = "${installer}/bin/nixstar";
        meta.description = "Preview or install Northstar";
      };
    };
}
