"""Refresh Word indexes and export PDF via a private LibreOffice UNO session.

Run with the system Python that ships python3-uno, not the application venv.
"""
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import uuid

import uno
from com.sun.star.beans import PropertyValue


def prop(name, value):
    result = PropertyValue()
    result.Name, result.Value = name, value
    return result


source = Path(sys.argv[1]).resolve()
destination = source.with_suffix('.pdf')
with tempfile.TemporaryDirectory(prefix='meeting-outline-office-') as profile:
    pipe = 'meeting_outline_' + uuid.uuid4().hex
    process = subprocess.Popen([
        'libreoffice', f'-env:UserInstallation={Path(profile).as_uri()}',
        '--headless', '--norestore', '--nodefault', '--nofirststartwizard',
        f'--accept=pipe,name={pipe};urp;StarOffice.ServiceManager',
    ], stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    document, desktop = None, None
    try:
        local = uno.getComponentContext()
        resolver = local.ServiceManager.createInstanceWithContext('com.sun.star.bridge.UnoUrlResolver', local)
        for attempt in range(150):
            try:
                context = resolver.resolve(f'uno:pipe,name={pipe};urp;StarOffice.ComponentContext')
                break
            except Exception:
                if process.poll() is not None:
                    raise RuntimeError(process.stderr.read().decode(errors='replace'))
                time.sleep(0.2)
        else:
            raise RuntimeError('LibreOffice startup timed out')
        desktop = context.ServiceManager.createInstanceWithContext('com.sun.star.frame.Desktop', context)
        document = desktop.loadComponentFromURL(source.as_uri(), '_blank', 0,
            (prop('Hidden', True), prop('UpdateDocMode', 3)))
        if document is None:
            raise RuntimeError('Unable to open Word outline')
        document.TextFields.refresh()
        for _ in range(2):
            for index in document.DocumentIndexes:
                index.update()
            document.refresh()
        document.store()
        document.storeToURL(destination.as_uri(), (prop('FilterName', 'writer_pdf_Export'), prop('Overwrite', True)))
        print('Updated Word indexes and exported PDF')
    finally:
        if document is not None:
            document.close(True)
        if desktop is not None:
            desktop.terminate()
        try:
            process.wait(timeout=10)
        except subprocess.TimeoutExpired:
            process.terminate()
            process.wait(timeout=5)
