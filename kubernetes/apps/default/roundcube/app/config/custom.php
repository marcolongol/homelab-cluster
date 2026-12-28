<?php
$config['use_https'] = true;
$config['request_url'] = 'https://webmail.${SECRET_DOMAIN}/';
$config['cipher_method'] = 'AES-256-CBC';
$config['username_domain_forced'] = true;
$config['identities_level'] = 3;
$config['oauth_provider'] = 'generic';
$config['oauth_provider_name'] = 'Authelia';
$config['oauth_client_id'] = getenv('ROUNDCUBE_OIDC_CLIENT_ID');
$config['oauth_issuer'] = 'https://auth.${SECRET_DOMAIN}';
$config['oauth_auth_uri'] = 'https://auth.${SECRET_DOMAIN}/api/oidc/authorization';
$config['oauth_token_uri'] = 'https://auth.${SECRET_DOMAIN}/api/oidc/token';
$config['oauth_identity_uri'] = 'https://auth.${SECRET_DOMAIN}/api/oidc/userinfo';
$config['oauth_scope'] = 'openid profile offline_access mailbox';
$config['oauth_identity_fields'] = ['mailbox'];
$config['oauth_login_redirect'] = true;
