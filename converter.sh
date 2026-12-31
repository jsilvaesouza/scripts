shopt -s nullglob
for f in *.{png,jpg,jpeg,webp}; do
    [ -f "$f" ] || continue
    ext="${f##*.}"
    [[ "${ext,,}" == "png" ]] && continue
    base="${f%.*}"
    magick "$f" "${base}.png" && rm -f "$f"
done
shopt -u nullglob
