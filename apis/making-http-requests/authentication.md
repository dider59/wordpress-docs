---
title: "Authentication"
handbook: "apis"
url: "https://developer.wordpress.org/apis/making-http-requests/authentication/"
order: 26
depth: 1
last_modified: "November 17, 2022"
prev: "https://developer.wordpress.org/apis/making-http-requests/advanced/"
next: "https://developer.wordpress.org/apis/quicktags/"
---
# Authentication

Many APIs will require you to make authenticated requests to access some endpoints.
A common authentication method is called HTTP Basic Authentication. It can be used
in WordPress using the ‘Authorization’ header [`wp_remote_get()`](https://developer.wordpress.org/reference/functions/wp_remote_get/).

```php
$args = array(
    'headers' => array(
        'Authorization' => 'Basic ' . base64_encode( YOUR_USERNAME . ':' . YOUR_PASSWORD )
    )
);
wp_remote_get( $url, $args );
```

HTTP Basic Auth is very insecure because it exposes the username and password and
is only used for testing and development. Check the documentation of the API you
want to access for more information on how to authenticate.

If you want to make authenticated requests to the WordPress REST API, check [this article](https://developer.wordpress.org/rest-api/using-the-rest-api/authentication/).
