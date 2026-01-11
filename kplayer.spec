%bcond clang 1

# TDE variables
%define tde_epoch 2
%if "%{?tde_version}" == ""
%define tde_version 14.1.5
%endif
%define pkg_rel 2

%define tde_pkg kplayer
%define tde_prefix /opt/trinity


%undefine __brp_remove_la_files
%define dont_remove_libtool_files 1
%define _disable_rebuild_configure 1

# fixes error: Empty %files file …/debugsourcefiles.list
%define _debugsource_template %{nil}

%define tarball_name %{tde_pkg}-trinity


Name:		trinity-%{tde_pkg}
Epoch:		%{tde_epoch}
Version:	0.6.3
Release:	%{?tde_version}_%{?!preversion:%{pkg_rel}}%{?preversion:0_%{preversion}}%{?dist}
Summary:	KPlayer is a TDE multimedia player
Group:		Applications/Multimedia
URL:		http://www.trinitydesktop.org/

License:	GPLv2+


Source0:		https://mirror.ppa.trinitydesktop.org/trinity/releases/R%{tde_version}/main/applications/multimedia/%{tarball_name}-%{tde_version}%{?preversion:~%{preversion}}.tar.xz

BuildSystem:    cmake

BuildOption:    -DCMAKE_BUILD_TYPE="RelWithDebInfo"
BuildOption:    -DCMAKE_INSTALL_PREFIX=%{tde_prefix}
BuildOption:    -DSHARE_INSTALL_PREFIX=%{tde_prefix}/share
BuildOption:    -DPLUGIN_INSTALL_DIR=%{tde_prefix}/%{_lib}/trinity
BuildOption:    -DBUILD_ALL=ON
BuildOption:    -DWITH_GCC_VISIBILITY=%{!?with_clang:ON}%{?with_clang:OFF}

BuildRequires:	trinity-tdelibs-devel >= %{tde_version}
BuildRequires:	trinity-tdebase-devel >= %{tde_version}
BuildRequires:	desktop-file-utils

BuildRequires:	trinity-tde-cmake >= %{tde_version}

%{!?with_clang:BuildRequires:	gcc-c++}

BuildRequires:	pkgconfig
BuildRequires:	libtool

# IDN support
BuildRequires:	pkgconfig(libidn)

# ACL support
BuildRequires:  pkgconfig(libacl)

# OPENSSL support
BuildRequires:  pkgconfig(openssl)

BuildRequires:  pkgconfig(xrender)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(ice)
BuildRequires:  pkgconfig(sm)

Requires:		mplayer


%description
KPlayer is a TDE multimedia player.
With KPlayer you can easily play a wide variety of video and audio  files and
streams using a rich and friendly interface that follows KDE standards.
This version was derived from the KDE3 branch 0.6.3 for the Trinity Desktop Environment

Features include

video, audio and subtitle playback from file, URL, DVD, VCD, audio CD, TV, DVB, and KDE I/O Slaves;
volume, contrast, brightness, hue and saturation controls;
zooming, full screen and fixed aspect options;
status and progress display and seeking;
multimedia library to organize your media files and streams;
configuration dialog;
file properties for setting file specific options.


%conf -p
unset QTDIR QTINC QTLIB
export PATH="%{tde_prefix}/bin:${PATH}"
export PKG_CONFIG_PATH="%{tde_prefix}/%{_lib}/pkgconfig:${PKG_CONFIG_PATH}"


%install -a
%find_lang %{tde_pkg}


%files -f %{tde_pkg}.lang
%defattr(-,root,root,-)
%{tde_prefix}/bin/kplayer
%{tde_prefix}/share/apps/kplayer/
%{tde_prefix}/share/icons/hicolor/*/apps/kplayer.png
%{tde_prefix}/share/icons/locolor/*/apps/kplayer.png
%{tde_prefix}/share/services/kplayerpart.desktop
%{tde_prefix}/%{_lib}/trinity/libkplayerpart.la
%{tde_prefix}/%{_lib}/trinity/libkplayerpart.so
%{tde_prefix}/share/applications/tde/kplayer.desktop
%{tde_prefix}/share/apps/konqueror/servicemenus/kplayer-actions.desktop
%{tde_prefix}/share/apps/konqueror/servicemenus/kplayer-directory.desktop
%{tde_prefix}/share/apps/konqueror/servicemenus/kplayer-next.desktop
%{tde_prefix}/share/apps/konqueror/servicemenus/kplayer-play-queue.desktop
%lang(da) %{tde_prefix}/share/doc/tde/HTML/da/kplayer/
%lang(en) %{tde_prefix}/share/doc/tde/HTML/en/kplayer/
%lang(es) %{tde_prefix}/share/doc/tde/HTML/es/kplayer/
%lang(it) %{tde_prefix}/share/doc/tde/HTML/it/kplayer/
%lang(pt) %{tde_prefix}/share/doc/tde/HTML/pt/kplayer/
%lang(sv) %{tde_prefix}/share/doc/tde/HTML/sv/kplayer/

