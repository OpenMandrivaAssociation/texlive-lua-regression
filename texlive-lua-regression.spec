%global tl_name lua-regression
%global tl_revision 74969

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.0.2
Release:	%{tl_revision}.1
Summary:	Add polynomial regressions to graphs
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/luatex/latex/lua-regression
License:	lppl1.3
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/lua-regression.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/lua-regression.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This LuaLaTeX package provides a simple interface for performing
polynomial regression on data sets. It allows users to specify the order
of the polynomial regression, the columns of the data set to use, and
whether to plot the results. The package also includes options for
confidence intervals and error bands.

