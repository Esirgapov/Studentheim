<?php
/*
Plugin Name: Studentheim
Description: Compare dorms, save favorites, and prepare your applications.
Author: Odilbek Madaminov
Version: 1.0
*/

if (!defined('ABSPATH')) {
    exit;
}

define('STUDENTHEIM_PATH', plugin_dir_path(__FILE__));

require_once STUDENTHEIM_PATH . '/includes/Storage/cpt-dormitories.php';
require_once STUDENTHEIM_PATH . '/includes/Admin/admin-menu.php';

new Studentheim_CPT_Dormitories();
new Studentheim_Admin_Menu();
