#
# Conditional build:
%bcond_without	fb		# fb frontend (nsfb/SDL based)
%bcond_without	gtk		# GTK+ (3) frontend
%bcond_with	qt		# Qt (6) frontend (seems unfinished, install not implemented)
%bcond_with	gstreamer	# GStreamer-based video support
%bcond_without	js		# JavaScript support
%bcond_without	libjxl		# JPEG-XL image support via libjxl
%bcond_with	pdf		# PDF export and GTK+ printing support via libharu [needs update?]
%bcond_without	webp		# WebP image support
#
Summary:	Light WWW browser with CSS support
Summary(pl.UTF-8):	Lekka przeglądarka WWW z obsługą CSS
Name:		netsurf
Version:	3.13
Release:	1
License:	GPL v2 with OpenSSL exception (code), MIT (artwork)
Group:		Applications/Networking
Source0:	https://download.netsurf-browser.org/netsurf/releases/source/%{name}-%{version}-src.tar.gz
# Source0-md5:	47d389aaf2c075f135fc80b763f25758
Source1:	%{name}.desktop
Patch0:		nsfb-ldflags.patch
Patch1:		%{name}-link.patch
Patch3:		optflags.patch
Patch4:		fixes.patch
URL:		https://netsurf-browser.org/
%if %{with qt}
BuildRequires:	Qt6Core-devel >= 6
BuildRequires:	Qt6Gui-devel >= 6
BuildRequires:	Qt6Widgets-devel >= 6
%endif
BuildRequires:	curl-devel
BuildRequires:	freetype-devel >= 2
%{?with_gstreamer:BuildRequires:	gstreamer0.10-devel >= 0.10}
%{?with_gtk:BuildRequires:	gtk+3-devel >= 3.2.24}
BuildRequires:	libCSS-devel >= 0.9.3
BuildRequires:	libdom-devel >= 0.5.0
%{?with_pdf:BuildRequires:	libharu-devel}
BuildRequires:	libhubbub-devel >= 0.4.0
%{?with_libjxl:BuildRequires:	libjxl-devel}
BuildRequires:	libjpeg-devel
BuildRequires:	libnsbmp-devel >= 0.1.8
%{?with_fb:BuildRequires:	libnsfb-devel >= 0.2.3}
BuildRequires:	libnsgif-devel >= 1.0.1
BuildRequires:	libnslog-devel >= 0.1.4
BuildRequires:	libnspsl-devel >= 0.1.8
BuildRequires:	libnsutils-devel >= 0.1.2
BuildRequires:	libparserutils-devel >= 0.2.6
BuildRequires:	libpng-devel
BuildRequires:	librsvg-devel
BuildRequires:	libsvgtiny-devel >= 0.1.9
BuildRequires:	libwapcaplet-devel >= 0.4.4
%{?with_webp:BuildRequires:	libwebp-devel}
BuildRequires:	openssl-devel
BuildRequires:	netsurf-buildsystem >= 1.11
BuildRequires:	nsgenbind >= 0.10
BuildRequires:	perl-HTML-Parser
BuildRequires:	pkgconfig
%{?with_qt:BuildRequires:	qt6-build >= 6}
BuildRequires:	rpm-build >= 4.6
BuildRequires:	sed >= 4.0
BuildRequires:	utf8proc-devel >= 2.4.0
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
NetSurf is a multi-platform lightweight web browser. Its aim is to
provide comprehensive rendering of HTML 5 with CSS 2 in a small
resource footprint while remaining fast.

%description -l pl.UTF-8
NetSurf to wieloplatformowa, lekka przeglądarka WWW. Celem jest
zapewnienie kompletnego renderowania HTML 5 z CSS 2 przy małym
wykorzystanie zasobów, z zachowaniem dużej szybkości.

%package common
Summary:	NetSurf - common files
Summary(pl.UTF-8):	NetSurf - pliki wspólne
Group:		Applications/Networking
BuildArch:	noarch

%description common
NetSurf - common files.

%description common -l pl.UTF-8
NetSurf - wspólne pliki.

%package gtk
Summary:	NetSurf web browser - GTK+ version
Summary(pl.UTF-8):	Wersja GTK+ przeglądarki WWW NetSurf
Group:		Applications/Networking
Requires(post,postun):	desktop-file-utils
Requires:	%{name}-common = %{version}-%{release}
Requires:	libCSS%{?_isa} >= 0.9.3
Requires:	libdom%{?_isa} >= 0.5.0
Requires:	libhubbub%{?_isa} >= 0.4.0
Requires:	libnsbmp%{?_isa} >= 0.1.8
Requires:	libnsgif%{?_isa} >= 1.0.1
Requires:	libnspsl%{?_isa} >= 0.1.8
Requires:	libparserutils%{?_isa} >= 0.2.6
Requires:	libsvgtiny%{?_isa} >= 0.1.9
Requires:	libwapcaplet%{?_isa} >= 0.4.4
Requires:	utf8proc%{?_isa} >= 2.4.0

%description gtk
NetSurf is a multi-platform lightweight web browser. Its aim is to
provide comprehensive rendering of HTML 5 with CSS 2 in a small
resource footprint while remaining fast.

This package contains GTK+ version.

%description gtk -l pl.UTF-8
NetSurf to wieloplatformowa, lekka przeglądarka WWW. Celem jest
zapewnienie kompletnego renderowania HTML 5 z CSS 2 przy małym
wykorzystanie zasobów, z zachowaniem dużej szybkości.

Ten pakiet zawiera wersję GTK+.

%package sdl
Summary:	NetSurf web browser - SDL (framebuffer aware) version
Summary(pl.UTF-8):	Wersja SDL (obsługująca framebuffer) przeglądarki WWW NetSurf
Group:		Applications/Networking
Requires:	%{name}-common = %{version}-%{release}
Requires:	libCSS%{?_isa} >= 0.9.3
Requires:	libdom%{?_isa} >= 0.5.0
Requires:	libhubbub%{?_isa} >= 0.4.0
Requires:	libnsbmp%{?_isa} >= 0.1.8
Requires:	libnsfb%{?_isa} >= 0.2.3
Requires:	libnsgif%{?_isa} >= 1.0.1
Requires:	libnspsl%{?_isa} >= 0.1.8
Requires:	libparserutils%{?_isa} >= 0.2.6
Requires:	libsvgtiny%{?_isa} >= 0.1.9
Requires:	libwapcaplet%{?_isa} >= 0.4.4
Requires:	utf8proc%{?_isa} >= 2.4.0
Suggests:	fonts-TTF-DejaVu

%description sdl
NetSurf is a multi-platform lightweight web browser. Its aim is to
provide comprehensive rendering of HTML 5 with CSS 2 in a small
resource footprint while remaining fast.

This package contains SDL, framebuffer aware version.

%description sdl -l pl.UTF-8
NetSurf to wieloplatformowa, lekka przeglądarka WWW. Celem jest
zapewnienie kompletnego renderowania HTML 5 z CSS 2 przy małym
wykorzystanie zasobów, z zachowaniem dużej szybkości.

Ten pakiet zawiera wersję SDL, obsługującą framebuffer.

%prep
%setup -q
%patch -P0 -p1
%patch -P1 -p1
%patch -P3 -p1
%patch -P4 -p1

cat << EOF > Makefile.config
NETSURF_FB_FONTLIB := freetype
NETSURF_FB_FONTPATH := %{_datadir}/fonts/TTF
NETSURF_USE_NSSVG := YES
NETSURF_USE_RSVG := YES
NETSURF_GTK_MAJOR := 3
%{?with_webp:NETSURF_USE_WEBP := YES}
%{?with_gstreamer:NETSURF_USE_VIDEO := YES}
%{?with_pdf:NETSURF_USE_HARU_PDF := YES}
%{!?with_libjxl:NETSURF_USE_JPEGXL := NO}
EOF

%if %{with gstreamer}
# GStreamer 0.10 uses now deprecated glib mutex APIs
%{__sed} -i -e '/-DG_DISABLE_DEPRECATED/d' frontends/gtk/Makefile
%endif
# gdk-pixbuf 2.31 deprecates GdkPixdata
%{__sed} -i -e '/-DGDK_PIXBUF_DISABLE_DEPRECATED/d' frontends/gtk/Makefile

%build
export CC="%{__cc}"
# while cxx not needed, somewhy it helps race condition on carme build
export CXX="%{__cxx}"
# silence -Werror:
#src/surface/vnc.c: In function 'vnc_input':
#src/surface/vnc.c:489:9: error: variable 'ret' set but not used [-Werror=unused-but-set-variable]
export CFLAGS="%{rpmcflags} -Wno-error=unused-but-set-variable -D_GNU_SOURCE"
export CXXFLAGS="%{rpmcxxflags} -Wno-error=unused-but-set-variable -D_GNU_SOURCE"
export LDFLAGS="%{rpmldflags}"

# make -j1 or it won't find libwapcaplet/libwapcaplet.h

%if %{with gtk}
%{__make} \
	OPTLDFLAGS="%{rpmldflags}" \
	PREFIX=%{_prefix} \
	Q='' \
	TARGET=gtk
%endif

%if %{with fb}
%{__make} \
	OPTLDFLAGS="%{rpmldflags}" \
	PREFIX=%{_prefix} \
	Q='' \
	TARGET=framebuffer
%endif

%if %{with qt}
# Qt built with QT_REDUCE_RELOCATIONS requires PIC
export CFLAGS="%{rpmcflags} -Wno-error=unused-but-set-variable -D_GNU_SOURCE -fPIC"
export CXXFLAGS="%{rpmcxxflags} -Wno-error=unused-but-set-variable -D_GNU_SOURCE -fPIC"

%{__make} \
	OPTLDFLAGS="%{rpmldflags}" \
	PREFIX=%{_prefix} \
	Q='' \
	TARGET=qt
%endif

%install
rm -rf $RPM_BUILD_ROOT

%if %{with gtk}
%{__make} install \
	Q='' \
	PREFIX=%{_prefix} \
	TARGET=gtk \
	DESTDIR=$RPM_BUILD_ROOT

# compatibility with older PLD packages
ln -sf netsurf-gtk3 $RPM_BUILD_ROOT%{_bindir}/nsgtk

install -d $RPM_BUILD_ROOT%{_desktopdir}
cp -p %{SOURCE1} $RPM_BUILD_ROOT%{_desktopdir}
%endif

%if %{with fb}
%{__make} install \
	Q='' \
	PREFIX=%{_prefix} \
	TARGET=framebuffer \
	DESTDIR=$RPM_BUILD_ROOT

# compatibility with older PLD packages
ln -sf netsurf-fb $RPM_BUILD_ROOT%{_bindir}/nsfb
%endif

%if %{with qt}
%{__make} install \
	Q='' \
	PREFIX=%{_prefix} \
	TARGET=qt \
	DESTDIR=$RPM_BUILD_ROOT
%endif

%clean
rm -rf $RPM_BUILD_ROOT

%post gtk
%update_desktop_database_post

%postun gtk
%update_desktop_database_postun

%files common
%defattr(644,root,root,755)
%doc COPYING
%dir %{_datadir}/%{name}
%{_datadir}/%{name}/Messages
%{_datadir}/%{name}/SearchEngines
%{_datadir}/%{name}/default.ico
%{_datadir}/%{name}/languages
%{_datadir}/%{name}/*.css
%{_datadir}/%{name}/*.html
%{_datadir}/%{name}/*.png
%{_datadir}/%{name}/*.txt
%{_datadir}/%{name}/*.ui
%{_datadir}/%{name}/*.xpm
%{_datadir}/%{name}/icons
%{_datadir}/%{name}/throbber
%lang(de) %{_datadir}/%{name}/de
%{_datadir}/%{name}/en
%lang(fr) %{_datadir}/%{name}/fr
%lang(it) %{_datadir}/%{name}/it
%lang(ja) %{_datadir}/%{name}/ja
%lang(nl) %{_datadir}/%{name}/nl
%lang(zh_CN) %{_datadir}/%{name}/zh_CN

%if %{with gtk}
%files gtk
%defattr(644,root,root,755)
%attr(755,root,root) %{_bindir}/netsurf-gtk3
%attr(755,root,root) %{_bindir}/nsgtk
%{_desktopdir}/netsurf.desktop
%endif

%if %{with fb}
%files sdl
%defattr(644,root,root,755)
%attr(755,root,root) %{_bindir}/netsurf-fb
%attr(755,root,root) %{_bindir}/nsfb
%endif
