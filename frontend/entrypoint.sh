#!/bin/sh
set -e

API_BASE_URL=${API_BASE_URL:-http://localhost:8000}
export API_BASE_URL

envsubst '$API_BASE_URL' < /usr/share/nginx/html/config.js > /usr/share/nginx/html/config.js.tmp
mv /usr/share/nginx/html/config.js.tmp /usr/share/nginx/html/config.js

exec nginx -g 'daemon off;'
