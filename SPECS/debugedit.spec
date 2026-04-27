Name:           debugedit
Version:        5.0
Release:        1%{?dist}
Summary:        A tool for editing debug information in ELF files
Summary(ru):    Инструмент для редактирования отладочной информации в ELF-файлах

License:        GPL-3.0-or-later AND GPL-2.0-or-later AND LGPL-2.0-or-later
URL:            https://sourceware.org/debugedit
Source0:        https://sourceware.org/ftp/debugedit/%{version}/%{name}-%{version}.tar.xz

Patch0:         0001-tweak-find-debuginfo.patch
Patch1:         0002-do-not-check-for-exec-permission.patch
Patch2:         0003-tests-Handle-zero-directory-entry-in-.debug_line-DWA.patch
Patch4:         0004-scripts-find-debuginfo.in-retain-.note.GNU-stack-sec.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  gcc
BuildRequires:  help2man
BuildRequires:  make

Requires:       elfutils
Requires:       gawk
Requires:       xz
Requires:       (coreutils or coreutils-selinux)
Requires:       (gdb or gdb-minimal)
Requires:       dwz

%description
debugedit provides tools for rewriting DWARF debug information in ELF binaries.
It is used to normalize or relocate source paths, adjust build IDs, and to
generate debuginfo data via the find-debuginfo helper script.

%description -l ru
debugedit содержит инструменты для редактирования отладочной информации DWARF в
ELF-файлах. Пакет используется для нормализации/переноса путей к исходникам,
изменения идентификаторов сборок, а также для генерации debuginfo с помощью
вспомогательного скрипта find-debuginfo.

%prep
%autosetup -p1

%build
autoreconf -fvi
%configure
%make_build

%install
%make_install %{?_smp_mflags}
pushd %{buildroot}%{_bindir}
ln -srv find-debuginfo find-debuginfo.sh
popd

%check
sed -i 's/^\(C\|LD\)FLAGS=.*/\1FLAGS=""/' tests/atlocal
%make_build check

%files
%{_bindir}/debugedit
%{_bindir}/find-debuginfo
%{_bindir}/find-debuginfo.sh
%{_bindir}/sepdebugcrcfix
%{_mandir}/man1/debugedit.1*
%{_mandir}/man1/find-debuginfo.1*
%{_mandir}/man1/sepdebugcrcfix.1*

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 5.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
