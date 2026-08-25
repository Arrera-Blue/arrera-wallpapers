#!/bin/bash
set -e

echo "==> Installation des dépendances pour la construction de paquets RPM..."
sudo dnf install -y rpm-build rpmdevtools
