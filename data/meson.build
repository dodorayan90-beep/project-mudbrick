desktop_file = i18n.merge_file(
        input: 'io.adam.mudbrick.desktop.in',
       output: 'io.adam.mudbrick.desktop',
         type: 'desktop',
       po_dir: '../po',
      install: true,
  install_dir: join_paths(get_option('datadir'), 'applications')
)

desktop_utils = find_program('desktop-file-validate', required: false)
if desktop_utils.found()
  test('Validate desktop file', desktop_utils, args: [desktop_file])
endif

appstream_file = i18n.merge_file(
        input: 'io.adam.mudbrick.metainfo.xml.in',
       output: 'io.adam.mudbrick.metainfo.xml',
       po_dir: '../po',
      install: true,
  install_dir: join_paths(get_option('datadir'), 'metainfo')
)

appstreamcli = find_program('appstreamcli', required: false)
if appstreamcli.found()
  test('Validate appstream file', appstreamcli, args: ['validate', appstream_file])
endif

install_data('io.adam.mudbrick.gschema.xml',
  install_dir: join_paths(get_option('datadir'), 'glib-2.0/schemas')
)

configure_file(
  input: 'io.adam.mudbrick.service.in',
  output: 'io.adam.mudbrick.service',
  configuration: conf,
  install_dir: join_paths(get_option('datadir'), 'dbus-1', 'services')
)

gnome.compile_resources('mudbrick',
  'io.adam.mudbrick.gresource.xml',
  gresource_bundle: true,
  install: true,
  install_dir: join_paths(get_option('datadir'), 'mudbrick'),
)

install_data('icons/io.adam.mudbrick.svg',
  install_dir: get_option('datadir') / 'icons' / 'hicolor' / 'scalable' / 'apps'
)
