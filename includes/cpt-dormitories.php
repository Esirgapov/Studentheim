<?php

if (!defined('ABSPATH')) {
    exit;
}

class Studentheim_CPT_Dormitories {

    public function __construct() {
        add_action('init', [$this, 'register_cpt']);
        add_action('add_meta_boxes', [$this, 'cpt_meta_box']);
        add_action('save_post', [$this, 'save_meta_cpt']);
        add_action('post_edit_form_tag', function() {
            echo ' enctype="multipart/form-data"';
        });
        add_shortcode('dormitories_photo', [$this, 'display_photos_shortcode']);
    }

    public function register_cpt() {
        $args = [
            'public' => true,
            'show_ui' => true,
            'menu_icon' => 'dashicons-megaphone',
            'labels' => [
                'name' => 'Общаги',
                'singular_name' => 'Общага',
                'add_new' => 'Добавить общагу',
                'menu_name' => 'Общаги'
            ],
            'supports' => ['title', 'thumbnail'],
            'show_in_rest' => true,
            'has_archive' => true,
            'rewrite' => ['slug' => 'dormitories']
        ];

        register_post_type('dormitories', $args);
    }

    public function cpt_meta_box(){
        add_meta_box( 
            'cpt_meta', 
            'Детали', 
            [$this, 'cpt_meta_display'], 
            'dormitories', 
            'normal', 
            'high'
        );
    }
    
    public function cpt_meta_display($post){
        $price = get_post_meta(
            $post->ID, 
            'price', 
            true
        );

        $location = get_post_meta(
            $post->ID,
            'location',
            true
        );

        $facilities = get_post_meta(
            $post->ID,
            'facilities',
            true
        );

        $images_adit = get_post_meta(
            $post->ID,
            'images',
            true
        );

        $description = get_post_meta(
            $post->ID,
            'description',
            true
        );
        
        $url = get_post_meta(
            $post->ID,
            'url',
            true
        );

        $phone = get_post_meta(
            $post->ID,
            'phone',
            true
        );

        $mail = get_post_meta(
            $post->ID,
            'mail',
            true
        );

        ?>

        <style>
            .cpt{
                width:360px;
            }
        </style>


        <p>
            <label>Ссылка :</label><br>
            <input name='url' type='text' class='url_input_cpt cpt' value='<?php echo $url; ?>'></input>
        </p>
            <a href="<?php echo esc_url($url); ?>" target="_blank" class="button">Перейти к оригиналу</a>
        <p>
            <label>Цена (€):</label><br>
            <input name='price' type='number' class='price_input_cpt cpt' value='<?php echo esc_attr($price); ?>'></input>
        </p>

        <p>
            <label>Локация :</label><br>
            <input name='location' type='text' class='location_input_cpt cpt' value='<?php echo esc_attr($location); ?>'></input>
        </p>
       
        <p>
            <label>Описание :</label><br>
            <input name='description' type='text' class='description_input_cpt cpt' value='<?php echo esc_attr($description); ?>' placeholder='Описание комнаты'></input>
        </p>

        <p>
            <label>Удобства :</label><br>
            <input name='facilities' type='text' class='facilities_input_cpt cpt' value='<?php echo esc_attr($facilities); ?>' placeholder='Например: car parking space, gym, community room'></input>
        </p>

        <p>
            <label>Доп фотки</label><br>
            <input type='file' name='images[]' multiple accept='image/*'></input>
        </p>

        <p>
            <label>Телефон :</label><br>
            <input type='tel' name='phone' class='phone_input_cpt cpt' value='<?php echo esc_attr($phone); ?>'></input>
        </p>

        <p>
            <label>Почта :</label><br>
            <input type='email' name='mail' class='mail_input_cpt cpt' value='<?php echo esc_attr($mail); ?>'></input>
        <p>
        <?php

        if(!empty($images_adit) && is_array($images_adit)){
            echo '<div style="display:flex;gap:10px;flex-wrap:wrap;">';
            foreach ($images_adit as $image_id) {
                echo '<div style="display:flex;flex-direction:column; align-items:center; gap:6px;">';
                echo wp_get_attachment_image($image_id, 'thumbnail');
                echo '<button style="width: 150px;" name="delete_image" value="' . $image_id . '">Удалить</button> ';
                echo '</div>';
            };
            echo '</div>';
        }

    }


    function save_meta_cpt($post_id){
        if (wp_is_post_revision($post_id)) {
            return;
        }

        if (!current_user_can('edit_post', $post_id)) {
            return;
        }

        if (defined('DOING_AUTOSAVE') && DOING_AUTOSAVE){
            return;
        }
        
        if(get_post_type($post_id) !== 'dormitories'){
            return;
        }

        if (isset($_POST['price'])){
            update_post_meta(
                $post_id, 
                'price', 
                $_POST['price']
            );
        }

        if (isset($_POST['location'])){
            update_post_meta(
                $post_id, 
                'location', 
                $_POST['location']
            );
        }

        if (isset($_POST['facilities'])){
            update_post_meta(
                $post_id,
                'facilities',
                $_POST['facilities']
            );
        }

        if (isset($_POST['description'])){
            update_post_meta(
                $post_id,
                'description',
                $_POST['description']
            );
        }

        if (isset($_POST['url'])){
            update_post_meta(
                $post_id,
                'url',
                $_POST['url']
            );
        }

        if (isset($_POST['phone'])){
            update_post_meta(
                $post_id,
                'phone',
                $_POST['phone']
            );
        }

        if (isset($_POST['mail'])){
            update_post_meta(
                $post_id,
                'mail',
                $_POST['mail']
            );
        }

        if(!empty($_POST['delete_image'])){
            $delete_image_id = (int) $_POST['delete_image'];

            $images = get_post_meta($post_id, 'images', true);

            if(is_array($images)){
                $images = array_diff($images, [$delete_image_id]);
            }

            update_post_meta(
                $post_id,
                'images',
                $images
            );
        
            wp_delete_attachment($delete_image_id, true);
        }

        if(!empty($_FILES['images']['name'][0])){
            require_once(ABSPATH . 'wp-admin/includes/file.php');
            require_once(ABSPATH . 'wp-admin/includes/media.php');
            require_once(ABSPATH . 'wp-admin/includes/image.php');

            $image_ids = [];

            $old_images = get_post_meta($post_id, 'images', true);
            if(!is_array($old_images)){
                $old_images = [];
            }

            foreach ($_FILES['images']['name'] as $key => $name) {
                if ($_FILES['images']['error'][$key] !== 0) {
                    continue;
                }

                $file = [
                    'name'     => $_FILES['images']['name'][$key],
                    'type'     => $_FILES['images']['type'][$key],
                    'tmp_name' => $_FILES['images']['tmp_name'][$key],
                    'error'    => $_FILES['images']['error'][$key],
                    'size'     => $_FILES['images']['size'][$key],
                ];

                $uploaded = wp_handle_upload($file, ['test_form' => false]);

                if (!isset($uploaded['error'])) {
                    $attachment_id = wp_insert_attachment([
                        'post_mime_type' => $uploaded['type'],
                        'post_title'     => pathinfo($uploaded['file'], PATHINFO_FILENAME),
                        'post_status'    => 'inherit'
                    ], $uploaded['file'], $post_id);

                    $attach_data = wp_generate_attachment_metadata($attachment_id, $uploaded['file']);
                    wp_update_attachment_metadata($attachment_id, $attach_data);

                    $image_ids[] = $attachment_id;
                }
            }

            error_log(print_r($image_ids, true));

            $image_ids = array_merge($old_images, $image_ids);

            if (!empty($image_ids)){
                update_post_meta($post_id, 'images', $image_ids);
            }
        }    
    }


    public function display_photos_shortcode($atts){
        $post_id = get_the_ID();
        $main_photo_id = get_post_thumbnail_id($post_id);
        $adid_photos_id = get_post_meta($post_id, 'images', true);

        if(!is_array($adid_photos_id)){
            $adid_photos_id = [];
        }

        $all_photos = [];

        if($main_photo_id){
            $all_photos[] = $main_photo_id;
        }

        $all_photos = array_merge($all_photos, $adid_photos_id);

        ob_start();
        echo "<div class='dormitories_photos'>";
        foreach ($all_photos as $photo_one) {
            echo '<div class="dormitorie_slide">';
            echo wp_get_attachment_image($photo_one, 'large');
            echo '</div>';
        }
        echo "</div>";
        ?>
        <style>
            .dormitories_photos {
                display: flex !important;
                gap: 10px;
                overflow-x: auto;
                flex-wrap:wrap;
            }
            
            .dormitories_photos img {
                max-width: 200px !important;
                height: auto;
            }
            .dormitorie_slide{
                display:flex !important;
                flex-direction:column !important; 
                align-items:center !important; 
                gap:6px;
             }
            
            </style>
<?php   
return ob_get_clean();

    }

}
