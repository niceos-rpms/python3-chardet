Name:           python3-chardet
Version:        5.2.0
Release:        1%{?dist}
Summary:        A universal character encoding detector in Python
Summary(ru):    Универсальный детектор кодировок символов на Python

License:        LGPL-2.1-only AND LGPL-2.1-or-later AND LGPL-2.0-or-later AND CC-BY-SA-2.5
URL:            https://pypi.org/project/chardet
Source0:        https://github.com/chardet/chardet/archive/refs/tags/%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-setuptools
BuildRequires:  python3-xml
%if 0%{?with_check}
BuildRequires:  python3-pytest
%endif

Requires:       python3
Requires:       python3-setuptools

%description
chardet is a universal character encoding detector implemented in Python.

%description -l ru
chardet — универсальный детектор кодировок символов, реализованный на Python.

%prep
%autosetup -p1 -n chardet-%{version}

%build
%pyproject_wheel

%install
%pyproject_install

%if 0%{?with_check}
%check
%pytest -v
%endif

%files
%{python3_sitelib}/*
%{_bindir}/chardetect

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 5.2.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
