%define reponame memcached-for-Tcl
Name:           TclMemcache
Version:        1.3.2
Release:        0
Summary:        Tcl Binding to libmemcached
License:        BSD-3-Clause
Group:          Development/Languages/Tcl
URL:            https://github.com/bovine/memcached-for-Tcl
Source:         https://github.com/flightaware/memcached-for-Tcl/archive/refs/tags/v%{version}.tar.gz#/%{reponame}-%{version}.tar.gz
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  make
BuildRequires:  gcc
BuildRequires:  libmemcached-devel
BuildRequires:  tcl-devel
Requires:       tcl
BuildRoot:      %{_tmppath}/%{name}-%{version}-build

%description
This package provides a Tcl interface to the memcached servers.

%prep
%autosetup -n %{reponame}-%{version}

%build
%configure
make %{?_smp_mflags}

%install
%make_install pkglibdir=%{tcl_archdir}/%{name}%{version}

%clean
rm -rf %{buildroot}

%files
%defattr(-,root,root,-)
%{tcl_archdir}/TclMemcache%{version}

%changelog

