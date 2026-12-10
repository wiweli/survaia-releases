"""Construit l'archive .zip d'un mod de Survaïa a partir de son dossier.

    python outils/mods/construire_mod.py <dossier du mod> [archive.zip]

Le dossier contient mod.cfg a sa racine et les fichiers aux chemins du jeu
(sans « res:// ») : objets/definitions/baton.tres remplace le baton du jeu,
mods/<id>/... s'ajoute. Sans archive donnee : <dossier>.zip a cote du dossier.
Copier ensuite l'archive dans le dossier des mods (menu Mods > Ouvrir le
dossier des mods).

Ne met que des donnees : le jeu refuse tout mod qui contient du code
(.gd, script dans une ressource...). Pour des modeles ou images importes
par Godot, exporter plutot un « PCK/ZIP » depuis l'editeur (voir
docs/ARCHITECTURE.md, « Mods »).
"""
import pathlib
import sys
import zipfile

IGNORES = {".gdignore", ".DS_Store", "Thumbs.db"}


def construire(dossier: pathlib.Path, archive: pathlib.Path) -> int:
    if not (dossier / "mod.cfg").is_file():
        print(f"Pas de mod.cfg dans {dossier}")
        return 1
    fichiers = sorted(p for p in dossier.rglob("*") if p.is_file() and p.name not in IGNORES)
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as zip_mod:
        for fichier in fichiers:
            nom = fichier.relative_to(dossier).as_posix()
            # Date fixe : la meme archive (et la meme empreinte) a chaque construction.
            info = zipfile.ZipInfo(nom, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            zip_mod.writestr(info, fichier.read_bytes())
    print(f"{archive} : {len(fichiers)} fichiers")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    source = pathlib.Path(sys.argv[1]).resolve()
    sortie = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else source.with_suffix(".zip")
    sys.exit(construire(source, sortie))
