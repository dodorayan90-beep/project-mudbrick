project('mudbrick', 'c',
          version: '0.1.0',
    meson_version: '>= 0.62.0',
  default_options: [ 'warning_level=2', 'werror=false', 'cpp_std=c++2a' ],
)

i18n = import('i18n')
gnome = import('gnome')

conf = configuration_data()
conf.set_quoted('APP_ID', 'io.adam.mudbrick')
conf.set_quoted('PACKAGE_NAME', 'mudbrick')
conf.set_quoted('PACKAGE_VERSION', meson.project_version())
conf.set_quoted('GETTEXT_PACKAGE', 'mudbrick')
conf.set('bindir', join_paths(get_option('prefix'), get_option('bindir')))

# Add subdirs - order matters!
subdir('data')
subdir('src')
subdir('po')

gnome.post_install(
     glib_compile_schemas: true,
    gtk_update_icon_cache: false,
  update_desktop_database: true,
)
