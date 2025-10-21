#!/bin/bash

# Render script for Plato's Divided Line Proof animation
# Usage: ./render.sh [quality]
# Quality options: low, medium, high (default), 4k

QUALITY="${1:-high}"

echo "====================================="
echo "Plato's Divided Line Proof Renderer"
echo "====================================="
echo ""

case "$QUALITY" in
  low)
    echo "Rendering in LOW quality (480p)..."
    manim -pql divided_line_proof.py
    ;;
  medium)
    echo "Rendering in MEDIUM quality (720p)..."
    manim -pqm divided_line_proof.py
    ;;
  high)
    echo "Rendering in HIGH quality (1080p)..."
    manim -pqh divided_line_proof.py
    ;;
  4k)
    echo "Rendering in 4K quality (2160p)..."
    echo "Warning: This may take 15-20 minutes..."
    manim -pqk divided_line_proof.py
    ;;
  *)
    echo "Unknown quality: $QUALITY"
    echo "Valid options: low, medium, high, 4k"
    exit 1
    ;;
esac

echo ""
echo "====================================="
echo "Rendering complete!"
echo "====================================="
