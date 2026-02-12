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
        $url_api = 'http://143.198.67.3:8000/api/';
        $user = 'odilbek';
        $password = '385f95f2eecb83fdb44d2dd1dcb5e99f2be20f19';

        $old_access_token = '';

        $response_token = wp_remote_post(
            $url_api . 'token/',
            array(
                'headers' => array(
                    'Content-Type' => 'application/json'
                ),
                'body' => json_encode(array(
                    'username' => $user,
                    'password' => $password
                ))
            )
            );

        if (is_wp_error($response_token)){
            echo $response_token->get_error_message();
        }


        $data = json_decode(wp_remote_retrieve_body($response_token), true);

        $access_token = $data['access'];
        $refresh_token = $data['refresh'];

        $response = wp_remote_get( 
            $url_api . 'filials/',
            array(
                'method' => 'GET',
                'headers' => array(
                    'Authorization' => 'Bearer ' . $access_token
                )
            )
        );

        $data = json_decode(wp_remote_retrieve_body($response));

        echo '<pre>';
        echo json_encode($data, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE);
        echo '<pre>';
    }
}
