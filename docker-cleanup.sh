#!/usr/bin/env bash
set -euo pipefail

# Stop alle draaiende containers, als die er zijn
mapfile -t containers < <(docker ps -q)
if ((${#containers[@]})); then
  docker stop "${containers[@]}"
else
  echo "Geen draaiende containers."
fi

# Verwijder gestopte containers en ongebruikte netwerken
docker container prune -f
docker network prune -f
docker volume prune -f
