Name:           mandoc
Version:        1.14.6
Release:        1%{?dist}
Summary:        mandoc - a compiler for mdoc and man formats
Summary(ru):    mandoc - компилятор форматов mdoc и man
License:        ISC AND BSD-2-Clause AND BSD-3-Clause
URL:            https://mandoc.bsd.lv/
Source0:        https://mandoc.bsd.lv/snapshots/mandoc-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(IPC::Open3)
BuildRequires:  zlib-devel

Requires(post):   /usr/sbin/update-alternatives
Requires(postun): /usr/sbin/update-alternatives
Requires(preun):  /usr/sbin/update-alternatives

# RU: Пакет общей библиотеки удалён по согласованию с upstream; сохраняем Provides/Obsoletes для совместимости.
# EN: The shared library subpackage was removed per upstream; keep Provides/Obsoletes for compatibility.
Provides:       libmandoc = %{version}-%{release}
Obsoletes:      libmandoc <= 1.14.5-10

%description
mandoc is a suite of tools for formatting and displaying UNIX manual pages and
mdoc documents. It provides fast and lightweight man page rendering and supports
conversion of documents to formats such as HTML, PDF, and PostScript.

%description -l ru
mandoc — набор утилит для форматирования и отображения страниц руководства
(man-страниц) и документов в формате mdoc. Отличается высокой скоростью и
минимальными зависимостями, а также поддерживает конвертацию документов в
форматы HTML, PDF и PostScript.

%package -n libmandoc-devel
Summary:        Development files for the mandoc library
Summary(ru):    Файлы для разработки для библиотеки mandoc

%description -n libmandoc-devel
This package contains headers and the static library for developing software
that uses mandoc internals.

%description -l ru -n libmandoc-devel
Пакет содержит заголовочные файлы и статическую библиотеку для разработки
приложений, использующих внутренние компоненты mandoc.

%prep
%autosetup -p1

%build
# RU: Это не autoconf-проект; настройки читаются из configure.local.
# EN: This is not an autoconf project; settings are read from configure.local.
echo 'PREFIX=%{_prefix}'           >  configure.local
echo 'BINDIR=%{_bindir}'           >> configure.local
echo 'SBINDIR=%{_sbindir}'         >> configure.local
echo 'MANDIR=%{_mandir}'           >> configure.local
echo 'INCLUDEDIR=%{_includedir}'   >> configure.local
echo 'LIBDIR=%{_libdir}'           >> configure.local

# RU: Со стандартными настройками rpmlint ругается на hardlink'и; используем симлинки.
# EN: With default settings rpmlint complains about cross-directory hardlinks; use symlinks.
echo 'LN="ln -sf"'                 >> configure.local

echo 'MANM_MANCONF=mandoc.conf'    >> configure.local

# RU: Переопределяем права установки, чтобы post-install правки rpmbuild были возможны.
# EN: Override install permissions so rpmbuild post-install tweaks are possible.
echo 'INSTALL_PROGRAM="${INSTALL} -m 0755"' >> configure.local
echo 'INSTALL_LIB="${INSTALL} -m 0755"'     >> configure.local
echo 'INSTALL_MAN="${INSTALL} -m 0644"'     >> configure.local
echo 'INSTALL_DATA="${INSTALL} -m 0644"'    >> configure.local

echo 'INSTALL_LIBMANDOC=1'         >> configure.local

echo 'CFLAGS="%{optflags} -fPIC"'  >> configure.local
./configure
%make_build

%install
%make_install

# Ensure headers do not have the execute bit set
chmod -x %{buildroot}%{_includedir}/*.h

# Rename files for alternative usage
mv %{buildroot}%{_bindir}/man                 %{buildroot}%{_bindir}/man.mandoc
mv %{buildroot}%{_bindir}/apropos             %{buildroot}%{_bindir}/apropos.mandoc
mv %{buildroot}%{_bindir}/whatis              %{buildroot}%{_bindir}/whatis.mandoc
mv %{buildroot}%{_bindir}/soelim              %{buildroot}%{_bindir}/soelim.mandoc
mv %{buildroot}%{_sbindir}/makewhatis         %{buildroot}%{_sbindir}/makewhatis.mandoc
mv %{buildroot}%{_mandir}/man1/apropos.1       %{buildroot}%{_mandir}/man1/apropos.mandoc.1
mv %{buildroot}%{_mandir}/man1/man.1           %{buildroot}%{_mandir}/man1/man.mandoc.1
mv %{buildroot}%{_mandir}/man1/soelim.1        %{buildroot}%{_mandir}/man1/soelim.mandoc.1
mv %{buildroot}%{_mandir}/man1/whatis.1        %{buildroot}%{_mandir}/man1/whatis.mandoc.1
mv %{buildroot}%{_mandir}/man7/man.7           %{buildroot}%{_mandir}/man7/man.mandoc.7
mv %{buildroot}%{_mandir}/man7/roff.7          %{buildroot}%{_mandir}/man7/roff.mandoc.7
mv %{buildroot}%{_mandir}/man7/eqn.7           %{buildroot}%{_mandir}/man7/eqn.mandoc.7
mv %{buildroot}%{_mandir}/man7/tbl.7           %{buildroot}%{_mandir}/man7/tbl.mandoc.7
mv %{buildroot}%{_mandir}/man8/makewhatis.8    %{buildroot}%{_mandir}/man8/makewhatis.mandoc.8

# Touch all the locations that update-alternatives will use
touch %{buildroot}%{_bindir}/man
touch %{buildroot}%{_bindir}/apropos
touch %{buildroot}%{_bindir}/whatis
touch %{buildroot}%{_bindir}/soelim
touch %{buildroot}%{_sbindir}/makewhatis
touch %{buildroot}%{_mandir}/man1/apropos.1
touch %{buildroot}%{_mandir}/man1/man.1
touch %{buildroot}%{_mandir}/man1/soelim.1
touch %{buildroot}%{_mandir}/man1/whatis.1
touch %{buildroot}%{_mandir}/man7/man.7
touch %{buildroot}%{_mandir}/man7/roff.7
touch %{buildroot}%{_mandir}/man7/eqn.7
touch %{buildroot}%{_mandir}/man7/tbl.7
touch %{buildroot}%{_mandir}/man8/makewhatis.8

%check
env LD_LIBRARY_PATH="$PWD" %make_build regress

%pre
# remove alternativized files if they are not symlinks
for f in man apropos whatis soelim; do
    [ -L %{_bindir}/$f ] || %{__rm} -f %{_bindir}/$f || :
    [ -L %{_mandir}/man1/$f.1.gz ] || %{__rm} -f %{_mandir}/man1/$f.1.gz || :
done
for f in man roff eqn tbl; do
    [ -L %{_mandir}/man7/$f.7.gz ] || %{__rm} -f %{_mandir}/man7/$f.7.gz || :
done
[ -L %{_sbindir}/makewhatis ] || %{__rm} -f %{_sbindir}/makewhatis || :
[ -L %{_mandir}/man8/makewhatis.8.gz ] || %{__rm} -f %{_mandir}/man8/makewhatis.8.gz || :

%postun
if [ $1 -ge 1 ]; then
    if [ "$(readlink /etc/alternatives/man)" = "%{_bindir}/man.mandoc" ]; then
        /usr/sbin/alternatives --set man %{_bindir}/man.mandoc || :
    fi

    if [ "$(readlink /etc/alternatives/soelim)" = "%{_bindir}/soelim.mandoc" ]; then
        /usr/sbin/alternatives --set soelim %{_bindir}/soelim.mandoc || :
    fi

    if [ "$(readlink /etc/alternatives/roff.7.gz)" = "%{_mandir}/man7/roff.mandoc.7.gz" ]; then
        /usr/sbin/alternatives --set roff.7.gz %{_mandir}/man7/roff.mandoc.7.gz || :
    fi

    if [ "$(readlink /etc/alternatives/man.7.gz)" = "%{_mandir}/man7/man.mandoc.7.gz" ]; then
        /usr/sbin/alternatives --set man.7.gz %{_mandir}/man7/man.mandoc.7.gz || :
    fi
fi

%post
/usr/sbin/update-alternatives --install %{_bindir}/man man %{_bindir}/man.mandoc 200 \
    --slave %{_bindir}/apropos apropos %{_bindir}/apropos.mandoc \
    --slave %{_bindir}/whatis whatis %{_bindir}/whatis.mandoc \
    --slave %{_sbindir}/makewhatis makewhatis %{_sbindir}/makewhatis.mandoc \
    --slave %{_mandir}/man1/apropos.1.gz apropos.1.gz %{_mandir}/man1/apropos.mandoc.1.gz \
    --slave %{_mandir}/man1/man.1.gz man.1.gz %{_mandir}/man1/man.mandoc.1.gz \
    --slave %{_mandir}/man1/whatis.1.gz whatis.1.gz %{_mandir}/man1/whatis.mandoc.1.gz \
    --slave %{_mandir}/man8/makewhatis.8.gz makewhatis.8.gz %{_mandir}/man8/makewhatis.mandoc.8.gz || :

/usr/sbin/update-alternatives --install %{_bindir}/soelim soelim %{_bindir}/soelim.mandoc 200 \
    --slave %{_mandir}/man1/soelim.1.gz soelim.1.gz %{_mandir}/man1/soelim.mandoc.1.gz || :

/usr/sbin/update-alternatives --install %{_mandir}/man7/roff.7.gz roff.7.gz %{_mandir}/man7/roff.mandoc.7.gz 200 \
    --slave %{_mandir}/man7/eqn.7.gz eqn.7.gz %{_mandir}/man7/eqn.mandoc.7.gz \
    --slave %{_mandir}/man7/tbl.7.gz tbl.7.gz %{_mandir}/man7/tbl.mandoc.7.gz || :

/usr/sbin/update-alternatives --install %{_mandir}/man7/man.7.gz man.7.gz %{_mandir}/man7/man.mandoc.7.gz 200 || :

%preun
if [ $1 -eq 0 ]; then
    /usr/sbin/update-alternatives --remove man man.mandoc || :
    /usr/sbin/update-alternatives --remove soelim soelim.mandoc || :
    /usr/sbin/update-alternatives --remove roff.7.gz roff.mandoc.7.gz || :
    /usr/sbin/update-alternatives --remove man.7.gz man.mandoc.7.gz || :
fi

%files
%license LICENSE
%{_bindir}/apropos.mandoc
%ghost %{_bindir}/apropos
%{_bindir}/demandoc
%{_bindir}/man.mandoc
%ghost %{_bindir}/man
%{_bindir}/mandoc
%{_bindir}/soelim.mandoc
%ghost %{_bindir}/soelim
%{_bindir}/whatis.mandoc
%ghost %{_bindir}/whatis
%{_sbindir}/makewhatis.mandoc
%ghost %{_sbindir}/makewhatis
%{_mandir}/man1/apropos.mandoc.1.gz
%ghost %{_mandir}/man1/apropos.1.gz
%{_mandir}/man1/demandoc.1.gz
%{_mandir}/man1/man.mandoc.1.gz
%ghost %{_mandir}/man1/man.1.gz
%{_mandir}/man1/mandoc.1.gz
%{_mandir}/man1/soelim.mandoc.1.gz
%ghost %{_mandir}/man1/soelim.1.gz
%{_mandir}/man1/whatis.mandoc.1.gz
%ghost %{_mandir}/man1/whatis.1.gz
%{_mandir}/man5/mandoc.conf.5.gz
%{_mandir}/man5/mandoc.db.5.gz
%{_mandir}/man7/eqn.mandoc.7.gz
%ghost %{_mandir}/man7/eqn.7.gz
%{_mandir}/man7/man.mandoc.7.gz
%ghost %{_mandir}/man7/man.7.gz
%{_mandir}/man7/mandoc_char.7.gz
%{_mandir}/man7/mdoc.7.gz
%{_mandir}/man7/roff.mandoc.7.gz
%ghost %{_mandir}/man7/roff.7.gz
%{_mandir}/man7/tbl.mandoc.7.gz
%ghost %{_mandir}/man7/tbl.7.gz
%{_mandir}/man8/makewhatis.mandoc.8.gz
%ghost %{_mandir}/man8/makewhatis.8.gz

%files -n libmandoc-devel
%license LICENSE
%{_includedir}/eqn.h
%{_includedir}/man.h
%{_includedir}/mandoc.h
%{_includedir}/mandoc_aux.h
%{_includedir}/mandoc_parse.h
%{_includedir}/mdoc.h
%{_includedir}/roff.h
%{_includedir}/tbl.h
%{_libdir}/libmandoc.a
%{_mandir}/man3/mandoc.3*
%{_mandir}/man3/mandoc_escape.3*
%{_mandir}/man3/mandoc_malloc.3*
%{_mandir}/man3/mansearch.3*
%{_mandir}/man3/mchars_alloc.3*
%{_mandir}/man3/tbl.3*

%changelog
* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 1.14.6-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
