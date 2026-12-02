#!/bin/sh
# Regenera tiendita.appcache. Correrlo después de cambiar cualquier archivo,
# para que el iPad descargue la versión nueva.
cd "$(dirname "$0")"
{
  echo "CACHE MANIFEST"
  echo "# version $(date +%Y%m%d-%H%M%S)"
  echo ""
  echo "CACHE:"
  ls *.html *.css *.js | sort
  ls iconos/*.png | sort
  ls img/*.png | sort
  echo ""
  echo "NETWORK:"
  echo "*"
} > tiendita.appcache
echo "Manifiesto listo: $(grep -c . tiendita.appcache) líneas"
