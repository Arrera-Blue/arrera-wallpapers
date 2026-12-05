Name:           arrera-wallpapers
Version:        2026.beta.1
Release:        3%{?dist}
Summary:        Fonds d'écran officiels pour Arrera Linux
License:        CC-BY-SA-4.0
BuildArch:      noarch

Source0:        %{name}-%{version}.tar.gz

%description
Collection officielle des fonds d'écran pour la distribution Arrera Linux.
Inclut les différentes déclinaisons de couleurs, des photographies et les définitions de métadonnées pour GNOME et Cinnamon.

%prep
%autosetup

%build
# Aucun binaire à compiler (assets graphiques)

%install
# Dossier des fonds d'écran
mkdir -p %{buildroot}%{_datadir}/backgrounds/arrera
install -p -m 644 wallpaper/*.png wallpaper/*.jpg %{buildroot}%{_datadir}/backgrounds/arrera/

# Définition pour les paramètres GNOME / Cinnamon
mkdir -p %{buildroot}%{_datadir}/gnome-background-properties
install -p -m 644 gnome-background-properties/*.xml %{buildroot}%{_datadir}/gnome-background-properties/

%files
%license LICENSE
%dir %{_datadir}/backgrounds/arrera
%{_datadir}/backgrounds/arrera/*.png
%{_datadir}/backgrounds/arrera/*.jpg
%{_datadir}/gnome-background-properties/arrera-wallpapers.xml

%changelog
* Sat Dec 05 2026 Baptiste P <contact@arrera-linux.org> - 2026.beta.1-3
- Ajout de 3 nouveaux fonds d'écran photographiques (Moon 1, 2 et 3)

* Sun Nov 22 2026 Baptiste P <contact@arrera-linux.org> - 2026.beta.1-2
- Ajout de 4 fonds d'écran photographiques (Boulogne-sur-Mer et Outreau)
- Prise en charge des fonds d'écran au format JPEG

* Tue Aug 25 2026 Baptiste P <contact@arrera-linux.org> - 1.0.0-1
- Version initiale des fonds d'écran Arrera (11 variations de couleurs)
