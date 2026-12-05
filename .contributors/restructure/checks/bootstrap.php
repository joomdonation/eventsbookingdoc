<?php
$runtime = rtrim(str_replace('\\', '/', getenv('EB_DOCS_CHECKS_DIR')), '/') . '/preview';
define('GRAV_ROOT', $runtime);
define('GRAV_WEBROOT', $runtime);
define('GRAV_USER_PATH', 'user');
define('GRAV_CACHE_PATH', $runtime . '/cache');
define('GRAV_LOG_PATH', $runtime . '/logs');
define('GRAV_TMP_PATH', $runtime . '/tmp');
define('GRAV_BACKUP_PATH', $runtime . '/backup');
define('GRAV_REQUEST_TIME', microtime(true));
$source = rtrim(str_replace('\\', '/', getenv('EB_DOCS_GRAV_ROOT')), '/');
$loader = require $source . '/vendor/autoload.php';
$grav = Grav\Common\Grav::instance(['loader' => $loader]);
$grav->setup();
$grav['locator']->addPath('user', '', ['user'], true);
$grav['locator']->addPath('system', '', [$source . '/system']);
$grav['locator']->addPath('page', '', ['user://pages'], true);
