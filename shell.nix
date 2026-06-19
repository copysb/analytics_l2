let
  pkgs = import (fetchTarball ("channel:nixpkgs-unstable")) { };

in

pkgs.mkShell {
  strictDeps = true;

  nativeBuildInputs = [
    pkgs.python312

    pkgs.python312Packages.requests
    pkgs.python312Packages.python-dotenv

    pkgs.pyright
    pkgs.ty
    pkgs.ruff
  ];

  buildInputs = [ ];

  shellHook = ''
  '';
}
