
#!/bin/bash
set -euo pipefail

echo "================================"
echo "       STALIN IPA SIGNER"
echo "================================"

IPA="${1:-}"

if [[ -z "$IPA" ]]; then
  echo "ERROR: No se indicó ningún archivo IPA."
  exit 1
fi

if [[ ! -f "$IPA" ]]; then
  echo "ERROR: El archivo no existe."
  exit 1
fi

if [[ "$IPA" != *.ipa ]]; then
  echo "ERROR: El archivo debe terminar en .ipa."
  exit 1
fi

TEMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TEMP_DIR"' EXIT

if ! unzip -t "$IPA" >/dev/null 2>&1; then
  echo "ERROR: El IPA no es válido."
  exit 1
fi

unzip -q "$IPA" -d "$TEMP_DIR"

APP="$(find "$TEMP_DIR/Payload" -maxdepth 1 -type d -name "*.app" -print -quit 2>/dev/null || true)"

if [[ -z "$APP" ]]; then
  echo "ERROR: No se encontró la aplicación."
  exit 1
fi

if [[ ! -f "$APP/Info.plist" ]]; then
  echo "ERROR: Falta Info.plist."
  exit 1
fi

BUNDLE_ID=$(/usr/libexec/PlistBuddy -c "Print :CFBundleIdentifier" "$APP/Info.plist" 2>/dev/null || true)

if [[ -z "$BUNDLE_ID" ]]; then
  echo "ERROR: No se encontró el Bundle ID."
  exit 1
fi

echo "VALIDACIÓN CORRECTA"
echo "Bundle ID: $BUNDLE_ID"
echo "El IPA está listo para la siguiente etapa."
