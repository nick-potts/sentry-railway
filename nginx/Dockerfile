FROM nginx:1.25.5-alpine

# Render /etc/nginx/templates/nginx.conf.template with envsubst on boot.
ENV NGINX_ENVSUBST_OUTPUT_DIR=/etc/nginx \
    NGINX_ENVSUBST_TEMPLATE_SUFFIX=.template

COPY nginx.conf /etc/nginx/templates/nginx.conf.template
