import os
import tempfile

import pytest


@pytest.mark.parametrize("nombre, extension", [
    ("voz.webm", ".webm"), ("../../etc/passwd", ".wav"), ("x.p/../../y", ".wav"), (None, ".wav"),
])
def test_el_nombre_recibido_no_determina_la_ruta(nombre, extension):
    from voice_processing import ruta_temporal

    ruta = ruta_temporal(nombre)
    assert os.path.dirname(ruta) == tempfile.gettempdir()
    assert ruta.endswith(extension)
    assert ruta != ruta_temporal(nombre)
