%global debug_package %nil

Name:		paperless-ngx
Version:	2.18.4
Release:	1
Source0:	https://github.com/paperless-ngx/paperless-ngx/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
Summary:	scan, index and archive all your physical documents
URL:		https://github.com/paperless-ngx/paperless-ngx
License:	GPL
Group:		Graphics/Scanning

BuildRequires:	findutils
BuildRequires:  lib64mariadb-devel
BuildRequires:  postgresql-devel
BuildRequires:  python%{pyver}dist(virtualenv)
BuildRequires:  python

Requires:   python
Requires:   unpaper
Requires:   redis
Requires:   sqlite
Requires:   poppler
Requires:   optipng
Requires:   imagemagick
Requires:   gnupg
Requires:   ghostscript
Requires:   file
Requires:   tesseract
Requires:   fonts-ttf-liberation

%description
scan, index and archive all your physical documents

%prep
%autosetup -p1

%build
%py_build

%install
%py_install

%files
%doc LICENSE README.md
%{py_sitedir}/*
