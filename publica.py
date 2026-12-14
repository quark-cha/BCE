"""Publicación mediante PUBLICAR. Víctor Estrada Díaz.
https://estradad.es/licencia.php — Código HL3 y condiciones éticas del autor.
"""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parent
LIB=ROOT if (ROOT/'PackPublica').is_dir() else ROOT.parent/'PUBLICAR'
sys.path.insert(0,str(LIB))
from PackPublica.entrada_proyecto import main
if __name__=='__main__':
    try:raise SystemExit(main(Path(__file__)))
    except Exception as error:
        print('PUBLICACIÓN DETENIDA:',error)
        raise SystemExit(1)
