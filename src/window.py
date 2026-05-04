from gi.repository import Adw, Gtk, Gio, WebKit

app.set_preferred_color_scheme(Adw.ColorScheme.PREFER_DARK)

@Gtk.Template(resource_path='/io/adam/mudbrick/window.ui')
class MudbrickWindow(Adw.ApplicationWindow):
    __gtype_name__ = 'MudbrickWindow'

    sheet = Gtk.Template.Child()
    web_view_container = Gtk.Template.Child()
    about_container = Gtk.Template.Child()

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.set_title("Mudbrick")
        self.web_view = WebKit.WebView()
        self.web_view.set_hexpand(True)
        self.web_view.set_vexpand(True)
        self.web_view_container.append(self.web_view)

        self.web_view.load_uri("https://new.express.adobe.com")

        about_action = Gio.SimpleAction.new("about", None)
        about_action.connect("activate", self.show_about_sheet)
        self.add_action(about_action)

    def show_about_sheet(self, action, param):
        child = self.about_container.get_first_child()
        while child:
            self.about_container.remove(child)
            child = self.about_container.get_first_child()

        clamp = Adw.Clamp(maximum_size=450, tightening_threshold=300)

        main_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=24)
        main_box.set_margin_top(32)
        main_box.set_margin_bottom(48)
        main_box.set_margin_start(24)
        main_box.set_margin_end(24)
        clamp.set_child(main_box)

        header_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        icon = Gtk.Image(icon_name="io.adam.mudbrick", pixel_size=128)
        icon.add_css_class("card") # Subtle styling

        title = Gtk.Label(label="Mudbrick")
        title.add_css_class("title-1")

        header_box.append(icon)
        header_box.append(title)
        main_box.append(header_box)

        info_group = Adw.PreferencesGroup(title="Application Info")

        version_row = Adw.ActionRow(title="Version", subtitle="0.1.0")
        version_row.add_prefix(Gtk.Image(icon_name="document-properties-symbolic"))
        info_group.add(version_row)

        source_row = Adw.ActionRow(title="Powered by", subtitle="Adobe Express")
        source_row.add_prefix(Gtk.Image(icon_name="web-browser-symbolic"))
        info_group.add(source_row)

        dev_row = Adw.ActionRow(title="Developer", subtitle="Adam")
        dev_row.add_prefix(Gtk.Image(icon_name="avatar-default-symbolic"))
        info_group.add(dev_row)

        main_box.append(info_group)


        close_btn = Gtk.Button(label="Done")
        close_btn.set_halign(Gtk.Align.CENTER)
        close_btn.set_size_request(160, -1)
        close_btn.add_css_class("pill")
        close_btn.add_css_class("suggested-action")
        close_btn.connect("clicked", lambda *_: self.sheet.set_open(False))

        main_box.append(close_btn)

        self.about_container.append(clamp)
        self.sheet.set_open(True)

    @Gtk.Template.Callback()
    def on_back_clicked(self, *args):
        if self.web_view.can_go_back(): self.web_view.go_back()

    @Gtk.Template.Callback()
    def on_forward_clicked(self, *args):
        if self.web_view.can_go_forward(): self.web_view.go_forward()

    @Gtk.Template.Callback()
    def on_refresh_clicked(self, *args):
        self.web_view.reload()

