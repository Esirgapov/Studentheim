<?php

if (!defined('ABSPATH')) {
    exit;
}

class Studentheim_Admin_Menu {

    public function __construct() {
        add_action('admin_menu', [$this, 'register_menu']);
    }

    public function register_menu() {
        add_menu_page(
            'Studentheim',
            'Модерация общаг',
            'manage_options',
            'studentheim-admin',
            [$this, 'render_page'],
            'dashicons-shield',
            25
        );
    }

    public function render_page() {
        echo "<h1>Studentheim Admin Panel 🚀</h1>";
    }
}
