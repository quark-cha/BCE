"""Cierre Git del publicador. Víctor Estrada Díaz; https://estradad.es/licencia.php.
Código HL3. Solo se llama tras terminar correctamente; no se ejecuta al importar.
"""
from pathlib import Path
import os,subprocess

def comprobar_inicio(root, argv=()):
    import runpy
    root=Path(root).resolve()
    policy=runpy.run_path(str(root/'proyecto/acuerdos_publicacion.py'))
    data=policy['leer_acuerdos'](root)
    if data.get('solo_generacion_local') or any(arg in {'--listar','--help','-h'} for arg in argv):
        return
    pending=[rule for rule in data.get('restricciones',[]) if set(rule['canales']) & {'web','zenodo'}]
    if pending:
        raise PermissionError('Publicación detenida por acuerdos indicados en publica.py: '+ '; '.join(rule['motivo'] for rule in pending))

def finalizar(root, argv=()):
    root=Path(root).resolve()
    if any(arg.split('=',1)[0] in {'--listar','--solo','--help','-h','--solo-zip','--root','--raiz','--output'} for arg in argv):
        print('Git: consulta o ejecución parcial; no se actualiza el repositorio.')
        return
    batch=root/'proyecto/git.bat'
    if not batch.is_file():
        raise FileNotFoundError('Falta proyecto/git.bat; la generación terminó, pero Git no se actualizó.')
    # La ruta es fija y local; no se interpola entrada del usuario en el intérprete.
    subprocess.run([os.environ.get('COMSPEC','cmd.exe'),'/d','/c',str(batch),'--actualizar'],cwd=root,check=True)
