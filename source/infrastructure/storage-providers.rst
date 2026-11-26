Compatible storage providers
============================

Supported providers
-------------------

Any storage supported by Rclone can be connected to deployments (Nextcloud, S3, ownCloud, Dropbox, Google Drive, Onedata, dCache, ...).
The Dashboard offers a one-click setup for Nextcloud-based storages and a manual option for the others (Rclone credentials).

* **AI4EOSC Storage** (:doc:`/components/core/nextcloud`): compatible by default; 500 GB per user; first access requires account validation by admins.

Integration requirements
------------------------

For a **custom Nextcloud**, it must allow cross-origin requests (``PROPFIND``) from the Dashboard domains. Example Apache configuration:

.. code-block:: apache

  <Directory "/var/www/nextcloud/">
    Options +FollowSymlinks
    AllowOverride All
    SetEnvIf Origin "^http(s)?://(.+\.)?(dev.ai4eosc\.eu|cloud.ai4eosc\.eu|dev.imagine-ai\.eu|cloud.imagine-ai\.eu)$" origin_is=$0
    <IfModule mod_headers.c>
      Header always set Strict-Transport-Security "max-age=15552000; includeSubdomains"
      Header always set Access-Control-Allow-Origin %{origin_is}e env=origin_is
      Header always set Access-Control-Allow-Credentials "true"
      Header always set Access-Control-Allow-Methods "PROPFIND"
      Header always set Access-Control-Allow-Headers "authorization,content-type"
    </IfModule>

    # Specific handling for OPTIONS requests
    <If "%{REQUEST_METHOD} == 'OPTIONS'">
      Header merge Access-Control-Allow-Origin %{origin_is}e env=PREFLIGHT_REQUEST_FROM_WEBSITE
      Header merge Access-Control-Allow-Methods "PROPFIND" env=PREFLIGHT_REQUEST_FROM_WEBSITE
      Header merge Access-Control-Allow-Headers "authorization,content-type" env=PREFLIGHT_REQUEST_FROM_WEBSITE
      Header merge Access-Control-Allow-Credentials "true" env=PREFLIGHT_REQUEST_FROM_WEBSITE
      RewriteEngine On
      RewriteCond %{REQUEST_METHOD} OPTIONS
      RewriteRule .* - [R=204,L]
    </If>

    <IfModule mod_dav.c>
      Dav off
    </IfModule>

    SetEnv HOME /var/www/nextcloud
    SetEnv HTTP_HOME /var/www/nextcloud
  </Directory>

Adding a new provider
---------------------

Providers supported by Rclone only need credentials; no platform change is required. Other external storage providers in use include Amazon S3, MinIO, Onedata and dCache.
