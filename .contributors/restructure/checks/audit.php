<?php
register_shutdown_function(static function () { if ($e = error_get_last()) file_put_contents(getenv('EB_DOCS_CHECKS_DIR').'/audit-error.json', json_encode($e)); });
ini_set('error_log', getenv('EB_DOCS_CHECKS_DIR').'/audit-error.log');
require __DIR__.'/bootstrap.php';
$grav->initializeCli();
$grav['config']->set('system.cache.enabled', false);
$grav['config']->set('system.cache.driver', 'array');
$grav['config']->set('system.twig.cache', false);
$grav['config']->set('system.pages.theme', 'learn2');
unset($grav['cache']);
$grav['cache'] = new class($grav) extends \Grav\Common\Cache {
    public function getCacheDriver() { return new \Doctrine\Common\Cache\ArrayCache(); }
};
$grav['pages']->init();
$grav->fireEvent('onPluginsInitialized');
$grav['themes']->init();
$grav['twig']->init();
$result=[];
foreach ($grav['pages']->all() as $page) {
    if (!$page->isPage()) continue;
    $r=['path'=>str_replace('\\','/',$page->path()), 'route'=>$page->route(), 'raw'=>$page->rawRoute(), 'aliases'=>$page->routeAliases(), 'title'=>$page->title(), 'visible'=>$page->visible(), 'published'=>$page->published(), 'routable'=>$page->routable(), 'redirect'=>$page->header()->redirect ?? null, 'error'=>null];
    try { $r['html']=$page->content(); } catch (Throwable $e) { $r['error']=$e->getMessage(); }
    $result[]=$r;
}
$manifest=json_decode(file_get_contents(getenv('EB_DOCS_REPO_ROOT').'/.contributors/restructure/manifest.json'), true);
$lookups=[];
foreach ($manifest['pages'] as $old) {
    $p=$grav['pages']->find($old['route'], true);
    $lookups[$old['route']]=$p ? str_replace('\\','/',$p->path()) : null;
}
$root=$grav['pages']->root();
$nav=[];
foreach($root->children()->visible() as $p) $nav[]=['title'=>$p->title(),'route'=>$p->route()];
$themeSamples=[];
foreach(['/features','/features/registration-options/waiting-list','/basic-setup/payment-plugins/stripe-checkout','/basic-setup/custom-fields','/scheduled-tasks/send-reminder-emails','/registrants-management/registrants','/getting-started/quick-setup'] as $url) {
    $p=$grav['pages']->find($url);
    try {
        unset($grav['page']);$grav['page']=$p;
        $grav->fireEvent('onPageInitialized');
        $output=$grav['twig']->processSite('html');
        file_put_contents(getenv('EB_DOCS_CHECKS_DIR').'/preview-'.str_replace('/','-',trim($url,'/')).'.html',$output);
        $themeSamples[]=['route'=>$url,'bytes'=>strlen($output),'error'=>null];
    } catch(Throwable $e) { $themeSamples[]=['route'=>$url,'error'=>$e->getMessage()]; }
}
$encoded=json_encode(['pages'=>$result,'old_routes'=>$lookups,'navigation'=>$nav,'theme_samples'=>$themeSamples],JSON_PRETTY_PRINT|JSON_UNESCAPED_SLASHES|JSON_UNESCAPED_UNICODE);
$encoded=str_replace(str_replace('\\','/',getenv('EB_DOCS_CHECKS_DIR')).'/preview/user/pages',str_replace('\\','/',getenv('EB_DOCS_REPO_ROOT')),$encoded);
file_put_contents(getenv('EB_DOCS_CHECKS_DIR').'/audit.json',$encoded);
echo count($result).' pages rendered; '.count($nav)." visible chapters\n";
