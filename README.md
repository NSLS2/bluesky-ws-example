# bluesky-ws-example

1. Run Redis, e.g.

```
docker run -d --rm --name tiled-test-redis -p 6379:6379 docker.io/redis:7-alpine
```

2. Run Tiled server with permission to serve files in `/tmp` (for Linux) and `/var` (For MacOS).

```
uv run --all-extras tiled serve catalog --temp --api-key secret --cache redis://localhost:6379 -r /tmp -r /var
```

3. Start the consumer.

```
uv run python consumer.py
```

4. Start the producer.


```
uv run python producer.py
```
