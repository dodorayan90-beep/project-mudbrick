import sys
import os
import gi

gi.require_version('Gtk', '4.0')
gi.require_version('Adw', '1')
gi.require_version('WebKit', '6.0')

from gi.repository import Gtk, Adw, Gio, WebKit

PKGDATADIR = '/app/share/mudbrick'

from .window import MudbrickWindow

class MudbrickApplication(Adw.Application):
    def __init__(self):
        super().__init__(application_id='io.adam.mudbrick',
                         flags=Gio.ApplicationFlags.FLAGS_NONE)

    def do_activate(self):
        window = self.props.active_window
        if not window:
            window = MudbrickWindow(application=self)
        window.present()

def main(version):
    resource_path = os.path.join(PKGDATADIR, 'mudbrick.gresource')

    if os.path.exists(resource_path):
        resource = Gio.Resource.load(resource_path)
        resource._register()
    else:
        print(f"Warning: Resource not found at {resource_path}")

    app = MudbrickApplication()
    return app.run(sys.argv)

