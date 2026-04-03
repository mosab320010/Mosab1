#!/bin/bash

# Redis Chaos Attack Script
# WARNING: This is for testing purposes only!

REDIS_HOST=${REDIS_HOST:-localhost}
REDIS_PORT=${REDIS_PORT:-6379}

echo "🐵 Chaos Monkey attacking Redis at $REDIS_HOST:$REDIS_PORT"

# Randomly delete keys
keys=$(redis-cli -h $REDIS_HOST -p $REDIS_PORT KEYS "*")
for key in $keys; do
    if [ $((RANDOM % 3)) -eq 0 ]; then
        echo "Deleting key: $key"
        redis-cli -h $REDIS_HOST -p $REDIS_PORT DEL $key
    fi
done

echo "Chaos attack complete!"
