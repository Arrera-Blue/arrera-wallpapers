Name:           arrera-wallpapers
Version:        2026.beta.1
Release:        1%{?dist}
Summary:        Fonds d'écran officiels pour Arrera Linux
License:        CC-BY-SA-4.0
BuildArch:      noarch

Source0:        %{name}-%{version}.tar.gz

%description
Collection officielle des fonds d'écran pour la distribution Arrera Linux.
Inclut les différentes déclinaisons de couleurs et les définitions de métadonnées pour GNOME et Cinnamon.

%prep
%autosetup

%build
# Aucun binaire à compiler (assets graphiques)

%install
# Dossier des fonds d'écran
mkdir -p %{buildroot}%{_datadir}/backgrounds/arrera
install -p -m 644 wallpaper/*.png %{buildroot}%{_datadir}/backgrounds/arrera/

# Définition pour les paramètres GNOME / Cinnamon
mkdir -p %{buildroot}%{_datadir}/gnome-background-properties
install -p -m 644 gnome-background-properties/*.xml %{buildroot}%{_datadir}/gnome-background-properties/

%files
%license LICENSE
%dir %{_datadir}/backgrounds/arrera
%{_datadir}/backgrounds/arrera/*.png
%{_datadir}/gnome-background-properties/arrera-wallpapers.xml

%changelog
* Tue Aug 25 2026 Baptiste P <contact@arrera-linux.org> - 1.0.0-1
- Version initiale des fonds d'écran Arrera (11 variations de couleurs)
