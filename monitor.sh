#!/bin/bash

SUCCESS=0
FAIL=0

for i in $(seq 1 300); do
    CODE=$(curl -s -o /dev/null -w "%{http_code}" \
        --max-time 0.5 http://localhost:8080/health)

    if [ "$CODE" = "200" ]; then
        SUCCESS=$((SUCCESS + 1))
    else
        FAIL=$((FAIL + 1))
    fi

    echo "Request $i: HTTP $CODE"
    sleep 0.1
done

echo "===================="
echo "Total requests: 300"
echo "Success: $SUCCESS"
echo "Failed: $FAIL"
echo "===================="
