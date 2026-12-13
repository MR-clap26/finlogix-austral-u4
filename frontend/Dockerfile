FROM nginx:alpine

RUN apk update && apk upgrade --no-cache

COPY nginx.conf /etc/nginx/nginx.conf
COPY index.html /usr/share/nginx/html/index.html

RUN chown -R nginx:nginx /usr/share/nginx/html /etc/nginx/nginx.conf /var/cache/nginx /var/log/nginx

USER nginx
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]