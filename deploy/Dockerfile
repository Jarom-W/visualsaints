# The build context is a tested Astro dist directory plus this nginx configuration.
FROM nginx:stable-alpine@sha256:8eb04fe3b385090e9aa02961f77398ad09b6bf33ab07f6669a5bb7acce22c0d3
ARG REVISION
LABEL org.opencontainers.image.source="https://github.com/Jarom-W/visualsaints" \
      org.opencontainers.image.revision=$REVISION
COPY nginx.conf /etc/nginx/nginx.conf
COPY dist/ /srv/public/
RUN test -f /srv/public/index.html && test -f /srv/public/404.html && printf '%s\n' "$REVISION" > /srv/public/revision.txt
USER 101:101
EXPOSE 8080
HEALTHCHECK --interval=5s --timeout=3s --start-period=2s --retries=4 \
  CMD wget -q -O /dev/null http://127.0.0.1:8080/ || exit 1
ENTRYPOINT ["nginx"]
CMD ["-g", "daemon off;"]
