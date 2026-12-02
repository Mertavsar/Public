<?php
/**
 * Instagram videoları: işletmenin Instagram hesabındaki son videolar (Reels) saatte bir
 * kendiliğinden çekilir ve Videolar bölümüne konur (Instagram API, Instagram ile giriş).
 *
 * - Kapak resimleri sitenin kendi uploads klasörüne indirilir; Instagram'ın linkleri birkaç günde
 *   geçersiz olduğu için sayfada Instagram linki değil, yerel kopya durur.
 * - Video dosyası da Instagram'da süreli bir linktir. Sayfaya kuzu/v1/ig/<id> adresi konur; bu adres
 *   o an geçerli olan linke yönlendirir (gerekirse Instagram'dan tazesini alır). Sayfa önbellekte
 *   günlerce kalsa da video açılır.
 * - Erişim anahtarı (token) 60 gün geçerlidir; haftada bir kendiliğinden uzatılır.
 * - Çekim başarısız olursa sitede son başarılı liste kalır.
 */
if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

/** API adresi; test için filtreyle değiştirilebilir. */
function kuzu_ig_api() {
	return untrailingslashit( apply_filters( 'kuzu_instagram_api', 'https://graph.instagram.com' ) );
}

function kuzu_ig_anahtar() {
	$a = get_option( 'kuzu_ayarlar', array() );
	return is_array( $a ) && ! empty( $a['instagram_anahtar'] ) ? (string) $a['instagram_anahtar'] : '';
}

function kuzu_ig_istek( $yol, $param ) {
	$r = wp_remote_get( kuzu_ig_api() . $yol . '?' . http_build_query( $param ), array( 'timeout' => 20 ) );
	if ( is_wp_error( $r ) ) {
		return new WP_Error( 'baglanti', 'Instagram\'a bağlanılamadı: ' . $r->get_error_message() );
	}
	$kod = (int) wp_remote_retrieve_response_code( $r );
	$y   = json_decode( (string) wp_remote_retrieve_body( $r ), true );
	if ( 200 !== $kod || ! is_array( $y ) ) {
		$m = is_array( $y ) && isset( $y['error']['message'] ) ? $y['error']['message'] : 'bilinmeyen hata';
		return new WP_Error( 'api', "Instagram hata verdi ($kod): $m" );
	}
	return $y;
}

/** Kısa kod (instagram.com/reel/KOD/) → gömme oynatıcı için. */
function kuzu_ig_kod( $link ) {
	return preg_match( '~instagram\.com/(?:[^/]+/)?(?:reel|reels|p|tv)/([A-Za-z0-9_-]+)~', (string) $link, $m ) ? $m[1] : '';
}

/** Açıklamanın ilk satırı, etiketsiz ve kısa: kartın altındaki başlık. */
function kuzu_ig_baslik( $metin ) {
	$ilk = trim( (string) strtok( str_replace( "\r", '', (string) $metin ), "\n" ) );
	$ilk = trim( preg_replace( '~[#@][\p{L}\p{N}_.]+~u', '', $ilk ) );
	$ilk = trim( preg_replace( '~\s{2,}~u', ' ', $ilk ), " \t-–—|·•:" );
	return mb_strlen( $ilk ) > 70 ? rtrim( mb_substr( $ilk, 0, 68 ) ) . '…' : $ilk;
}

function kuzu_ig_klasor() {
	$u = wp_upload_dir( null, false );
	return array( $u['basedir'] . '/kuzu-instagram', trailingslashit( set_url_scheme( $u['baseurl'] ) ) . 'kuzu-instagram/' );
}

function kuzu_instagram_yenile() {
	$durum = function ( $mesaj, $hata ) {
		update_option( 'kuzu_instagram_durum', array( 'zaman' => time(), 'mesaj' => $mesaj, 'hata' => $hata ), false );
		return $mesaj;
	};
	$key = kuzu_ig_anahtar();
	if ( ! $key ) {
		return $durum( 'Instagram bağlı değil; yalnızca YouTube linkleri gösteriliyor.', true );
	}
	kuzu_ig_uzat();
	$key = kuzu_ig_anahtar();

	$ben = kuzu_ig_istek( '/me', array( 'fields' => 'username', 'access_token' => $key ) );
	if ( is_wp_error( $ben ) ) {
		return $durum( $ben->get_error_message(), true );
	}
	$y = kuzu_ig_istek(
		'/me/media',
		array(
			'fields'       => 'id,media_type,media_product_type,media_url,thumbnail_url,permalink,caption,timestamp',
			'limit'        => 50,
			'access_token' => $key,
		)
	);
	if ( is_wp_error( $y ) ) {
		return $durum( $y->get_error_message(), true );
	}

	$adet            = max( 1, min( 30, (int) kuzu_ayar( 'instagram_adet' ) ) );
	list( $dir, $url ) = kuzu_ig_klasor();
	wp_mkdir_p( $dir );
	require_once ABSPATH . 'wp-admin/includes/file.php';

	$liste = array();
	foreach ( (array) ( $y['data'] ?? array() ) as $m ) {
		if ( 'VIDEO' !== ( $m['media_type'] ?? '' ) || empty( $m['permalink'] ) ) {
			continue;
		}
		$id = preg_replace( '~\D~', '', (string) ( $m['id'] ?? '' ) );
		if ( ! $id ) {
			continue;
		}
		// Kapak: bir kez indirilir, sonra yerelden gelir.
		$dosya = $dir . '/' . $id . '.jpg';
		if ( ! file_exists( $dosya ) && ! empty( $m['thumbnail_url'] ) ) {
			$tmp = download_url( $m['thumbnail_url'], 20 );
			if ( ! is_wp_error( $tmp ) ) {
				$boy = @getimagesize( $tmp ); // phpcs:ignore WordPress.PHP.NoSilencedErrors
				if ( $boy && in_array( $boy[2], array( IMAGETYPE_JPEG, IMAGETYPE_PNG, IMAGETYPE_WEBP ), true ) ) {
					copy( $tmp, $dosya );
				}
				wp_delete_file( $tmp );
			}
		}
		$liste[] = array(
			'id'     => $id,
			'kod'    => kuzu_ig_kod( $m['permalink'] ),
			'link'   => esc_url_raw( $m['permalink'] ),
			'video'  => esc_url_raw( (string) ( $m['media_url'] ?? '' ) ),
			'kapak'  => file_exists( $dosya ) ? $url . $id . '.jpg?v=' . filemtime( $dosya ) : '',
			'baslik' => kuzu_ig_baslik( $m['caption'] ?? '' ),
			'tarih'  => (string) ( $m['timestamp'] ?? '' ),
		);
		if ( count( $liste ) >= $adet ) {
			break;
		}
	}

	// Listeden düşen videoların kapakları silinir.
	$tut = wp_list_pluck( $liste, 'id' );
	foreach ( (array) glob( $dir . '/*.jpg' ) as $f ) {
		if ( ! in_array( basename( $f, '.jpg' ), $tut, true ) ) {
			wp_delete_file( $f );
		}
	}

	$kul = sanitize_user( (string) ( $ben['username'] ?? '' ) );
	update_option( 'kuzu_instagram', array( 'kullanici' => $kul, 'videolar' => $liste, 'zaman' => time() ), false );
	if ( ! $liste ) {
		return $durum( '@' . $kul . ' bağlı, ama hesapta henüz video yok.', false );
	}
	return $durum( '@' . $kul . ' hesabından ' . count( $liste ) . ' video alındı.', false );
}

/** Anahtarı 60 gün daha uzatır; en fazla haftada bir denenir. */
function kuzu_ig_uzat() {
	$key  = kuzu_ig_anahtar();
	$son  = (int) get_option( 'kuzu_instagram_uzatma', 0 );
	if ( ! $key || time() - $son < WEEK_IN_SECONDS ) {
		return;
	}
	update_option( 'kuzu_instagram_uzatma', time(), false );
	$y = kuzu_ig_istek( '/refresh_access_token', array( 'grant_type' => 'ig_refresh_token', 'access_token' => $key ) );
	if ( ! is_wp_error( $y ) && ! empty( $y['access_token'] ) ) {
		$a                      = get_option( 'kuzu_ayarlar', array() );
		$a['instagram_anahtar'] = sanitize_text_field( $y['access_token'] );
		$GLOBALS['kuzu_ig_sessiz'] = true; // kaydetme kancası yeniden çekmesin
		update_option( 'kuzu_ayarlar', $a );
		$GLOBALS['kuzu_ig_sessiz'] = false;
	}
}

/** Sitede gösterilecek Instagram videoları (bağlı değilse boş). */
function kuzu_instagram_videolari() {
	if ( ! kuzu_ig_anahtar() ) {
		return array();
	}
	$o = get_option( 'kuzu_instagram' );
	return is_array( $o ) && ! empty( $o['videolar'] ) ? $o['videolar'] : array();
}

function kuzu_instagram_kullanici() {
	$o = get_option( 'kuzu_instagram' );
	return kuzu_ig_anahtar() && is_array( $o ) ? (string) ( $o['kullanici'] ?? '' ) : '';
}

/**
 * /wp-json/kuzu/v1/ig/<id>: videonun o an geçerli dosyasına yönlendirir.
 * Kayıtlı link 6 saatten eskiyse Instagram'dan tazesi alınır (1 saat saklanır).
 */
add_action(
	'rest_api_init',
	function () {
		register_rest_route(
			'kuzu/v1',
			'/ig/(?P<id>\d+)',
			array(
				'methods'             => 'GET',
				'permission_callback' => '__return_true',
				'callback'            => function ( $req ) {
					$id = (string) $req['id'];
					$v  = null;
					foreach ( kuzu_instagram_videolari() as $x ) {
						if ( $x['id'] === $id ) {
							$v = $x;
						}
					}
					if ( ! $v ) {
						return new WP_Error( 'yok', 'Video bulunamadı.', array( 'status' => 404 ) );
					}
					$o      = get_option( 'kuzu_instagram' );
					$hedef  = $v['video'];
					$taze   = get_transient( 'kuzu_ig_v_' . $id );
					if ( $taze ) {
						$hedef = $taze;
					} elseif ( ! $hedef || time() - (int) ( $o['zaman'] ?? 0 ) > 6 * HOUR_IN_SECONDS ) {
						$y = kuzu_ig_istek( '/' . $id, array( 'fields' => 'media_url', 'access_token' => kuzu_ig_anahtar() ) );
						if ( ! is_wp_error( $y ) && ! empty( $y['media_url'] ) ) {
							$hedef = esc_url_raw( $y['media_url'] );
							set_transient( 'kuzu_ig_v_' . $id, $hedef, HOUR_IN_SECONDS );
						}
					}
					if ( ! $hedef ) {
						return new WP_Error( 'yok', 'Video dosyası yok.', array( 'status' => 404 ) );
					}
					// Yalnızca Instagram/Facebook dağıtım adreslerine yönlendirilir.
					$host = (string) wp_parse_url( $hedef, PHP_URL_HOST );
					if ( ! preg_match( '~(^|\.)(cdninstagram\.com|fbcdn\.net)$~', $host ) && ! apply_filters( 'kuzu_instagram_test', false ) ) {
						return new WP_Error( 'yok', 'Geçersiz video adresi.', array( 'status' => 404 ) );
					}
					$r = new WP_REST_Response( null, 302 );
					$r->header( 'Location', $hedef );
					$r->header( 'Cache-Control', 'private, max-age=300' );
					return $r;
				},
			)
		);
	}
);

// Saatte bir kendiliğinden: yeni paylaşılan video en geç bir saatte sitede.
add_action( 'kuzu_instagram_cek', 'kuzu_instagram_yenile' );
add_action(
	'init',
	function () {
		if ( kuzu_ig_anahtar() && ! wp_next_scheduled( 'kuzu_instagram_cek' ) ) {
			wp_schedule_event( time() + 60, 'hourly', 'kuzu_instagram_cek' );
		}
	}
);
add_action(
	'switch_theme',
	function () {
		wp_clear_scheduled_hook( 'kuzu_instagram_cek' );
	}
);

// Anahtar kaydedilince ya da değişince hemen çek.
add_action(
	'update_option_kuzu_ayarlar',
	function ( $eski, $yeni ) {
		$e = is_array( $eski ) ? ( $eski['instagram_anahtar'] ?? '' ) : '';
		$y = is_array( $yeni ) ? ( $yeni['instagram_anahtar'] ?? '' ) : '';
		$ea = is_array( $eski ) ? ( $eski['instagram_adet'] ?? '' ) : '';
		$ya = is_array( $yeni ) ? ( $yeni['instagram_adet'] ?? '' ) : '';
		if ( ! empty( $GLOBALS['kuzu_ig_sessiz'] ) ) {
			return;
		}
		if ( $y && ( $e !== $y || $ea !== $ya ) ) {
			if ( $e !== $y ) {
				update_option( 'kuzu_instagram_uzatma', time(), false ); // yeni anahtar zaten taze
			}
			kuzu_instagram_yenile();
		}
		if ( ! $y ) {
			wp_clear_scheduled_hook( 'kuzu_instagram_cek' );
		}
	},
	10,
	2
);

// Paneldeki "Instagram'ı şimdi yenile" butonu.
add_action(
	'admin_post_kuzu_instagram_yenile',
	function () {
		if ( ! current_user_can( 'manage_options' ) ) {
			wp_die( 'Yetkiniz yok.' );
		}
		check_admin_referer( 'kuzu_instagram_yenile' );
		kuzu_instagram_yenile();
		wp_safe_redirect( admin_url( 'admin.php?page=kuzu-ayarlar&ig=1#instagram' ) );
		exit;
	}
);
