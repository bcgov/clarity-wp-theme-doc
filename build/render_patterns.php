<?php
/**
 * Render Clarity pattern files outside WordPress.
 * Usage: php render_patterns.php <theme_dir> <slug> [<slug> ...]
 * Prints JSON: { slug: { meta: {...}, html: "..." }, icons: {...} }
 */
define( 'ABSPATH', '/' );
function __( $t, $d = null ) { return $t; }
function _x( $t, $c, $d = null ) { return $t; }
function esc_html__( $t, $d = null ) { return htmlspecialchars( $t, ENT_QUOTES ); }
function esc_attr__( $t, $d = null ) { return htmlspecialchars( $t, ENT_QUOTES ); }
function esc_html_e( $t, $d = null ) { echo htmlspecialchars( $t, ENT_QUOTES ); }
function esc_attr_e( $t, $d = null ) { echo htmlspecialchars( $t, ENT_QUOTES ); }
function _e( $t, $d = null ) { echo $t; }
function esc_html( $t ) { return htmlspecialchars( $t, ENT_QUOTES ); }
function esc_attr( $t ) { return htmlspecialchars( $t, ENT_QUOTES ); }
function esc_url( $u ) { return $u; }

$theme = rtrim( $argv[1], '/' );
$GLOBALS['theme'] = $theme;
function get_theme_file_uri( $p = '' ) { return '../' . ltrim( $p, '/' ); }

function get_theme_file_path( $p = '' ) { global $theme; return $theme . '/' . ltrim( $p, '/' ); }
function absint( $n ) { return abs( (int) $n ); }
function wp_list_pluck( $list, $field ) { $o = array(); foreach ( $list as $k => $v ) { $o[ $k ] = $v[ $field ]; } return $o; }

// Pull the icon functions from the theme without loading the rest of WordPress.
$src = file_get_contents( "$theme/inc/components.php" );
foreach ( array( 'bcgov_clarity_font_awesome_icons', 'bcgov_clarity_font_awesome_svg', 'bcgov_clarity_component_icons', 'bcgov_clarity_component_svg' ) as $fn ) {
    if ( preg_match( '/function ' . $fn . '\(.*?\n\}\n/s', $src, $m ) ) { eval( $m[0] ); }
}
$icons = bcgov_clarity_component_icons();

$out = array( 'patterns' => array(), 'icons' => array(), 'icon_labels' => array(), 'icon_groups' => array(), 'icon_keywords' => array(), 'ui' => array() );
foreach ( $icons as $k => $v ) {
    $out['icons'][ $k ] = bcgov_clarity_component_svg( $k );
    $out['icon_labels'][ $k ] = $v['label'];
    $out['icon_groups'][ $k ] = $v['group'];
    $out['icon_keywords'][ $k ] = $v['keywords'];
}
foreach ( array( 'arrow-left', 'arrow-right', 'chevron-down', 'chevron-right', 'xmark' ) as $ui ) { $out['ui'][ $ui ] = bcgov_clarity_font_awesome_svg( $ui, 20 ); }

foreach ( array_slice( $argv, 2 ) as $slug ) {
    $file = "$theme/patterns/$slug.php";
    $raw = file_get_contents( $file );
    $meta = array();
    if ( preg_match( '#/\*\*(.*?)\*/#s', $raw, $h ) ) {
        foreach ( explode( "\n", $h[1] ) as $line ) {
            if ( preg_match( '/^\s*\*\s*([A-Za-z ]+):\s*(.+)$/', $line, $mm ) ) { $meta[ trim( $mm[1] ) ] = trim( $mm[2] ); }
        }
    }
    ob_start();
    include $file;
    $html = ob_get_clean();
    $out['patterns'][ $slug ] = array( 'meta' => $meta, 'html' => trim( $html ) );
}
echo json_encode( $out, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE );
