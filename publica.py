"""Publicación mediante PUBLICAR. Víctor Estrada Díaz.
https://estradad.es/licencia.php — Código HL3 y condiciones éticas del autor.
"""

# RESTRICCIONES DE PUBLICACIÓN Y ACUERDOS PENDIENTES
# Autor: Víctor Estrada Díaz; https://estradad.es/licencia.php
# Añadir aquí cada colaboración pendiente, sus rutas, canales y motivo.
# Una lista vacía no concede nuevas autorizaciones ni cambia licencias ajenas.
# GitHub privado VH está permitido; PRIVADO y secretos permanecen excluidos.
ACUERDOS_PUBLICACION = {'excluir_siempre': ['PRIVADO/**',
                     'correos/**',
                     'conversaciones/**',
                     'credenciales/**',
                     'secrets/**',
                     '*linkedin.md',
                     '*linkedin.pdf'],
 'restricciones': [],
 'github_privado_permitido': None,
 'solo_generacion_local': False}

from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parent
LIB=ROOT if (ROOT/'PackPublica').is_dir() else ROOT.parent/'PUBLICAR'
sys.path.insert(0,str(LIB))
from PackPublica.entrada_proyecto import main
if __name__=='__main__':
    import runpy as _runpy_cierre, sys as _sys_cierre
    from pathlib import Path as _Path_cierre
    _raiz_cierre = _Path_cierre(__file__).resolve().parent
    _cierre_modulo = _runpy_cierre.run_path(str(_raiz_cierre / 'proyecto/cierre_publicacion.py'))
    _cierre_modulo['comprobar_inicio'](_raiz_cierre, _sys_cierre.argv[1:])
    _cierre_git = _cierre_modulo['finalizar']
    try:
        try:raise SystemExit(main(Path(__file__)))
        except Exception as error:
            print('PUBLICACIÓN DETENIDA:',error)
            raise SystemExit(1)
    except SystemExit as _salida_publicacion:
        if _salida_publicacion.code in (None, 0):
            _cierre_git(_raiz_cierre, _sys_cierre.argv[1:])
        raise
    else:
        _cierre_git(_raiz_cierre, _sys_cierre.argv[1:])
