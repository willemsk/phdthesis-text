#!/usr/bin/env bash
# Add the version stamp to a checkout of an old tag (before v1.5.0), so that its PDF shows the version
# like newer releases do: on the title page, the copyright page and in the PDF keywords.
# Usage: tools/stamp-version.sh DIR VERSION      e.g. tools/stamp-version.sh /tmp/v1.4 1.4
# Writes DIR/version.tex, loads it in DIR/thesis.tex and adds the three stamp lines to DIR/adsphd.cls
# at fixed anchor lines. A tree that already has version.tex is left alone.
set -euo pipefail
dir=${1:?usage: tools/stamp-version.sh DIR VERSION}
version=${2:?usage: tools/stamp-version.sh DIR VERSION}
cd "$dir"

if [ -e version.tex ]; then echo "version.tex exists; nothing to stamp"; exit 0; fi
printf '%% Added when this old release was rebuilt; see VERSIONING.md.\n\\newcommand{\\thesisversion}{%s}\n' \
  "$version" > version.tex

# Each edit must hit its anchor exactly once; perl exits 1 otherwise.
edit() {  # edit FILE PERL-SUBSTITUTION
  perl -0pi -e "\$n = ($2); die \"anchor not found in $1\\n\" unless \$n == 1" "$1"
}
edit thesis.tex 's/^(\\date\{[^\n]*\}\n)/$1\\input{version.tex}\n/m'
edit adsphd.cls 's/(\n)(  \\ifadsphd\@nohyperref\\else\n    \\hypersetup\{%)/$1  \\ifdefined\\thesisversion\\edef\\adsphd\@versionaskeyword{, v\\thesisversion}%\n  \\else\\def\\adsphd\@versionaskeyword{}\\fi\n$2/'
edit adsphd.cls 's/(\\\@authorf~\\\@authorl)(\\gitaskeyword\})/$1\\adsphd\@versionaskeyword$2/'
edit adsphd.cls 's/(\\begin\{center\}) \\\@date \\end\{center\}/$1 \\\@date\n\\ifdefined\\thesisversion \\\\[0.5ex] {\\small Version~\\thesisversion}\\fi\n\\end{center}/'
edit adsphd.cls 's/(\\\@addresspc\{\} \(Belgium\))\}/$1\\ifdefined\\thesisversion \\\\\nVersion~\\thesisversion\\fi}/'
echo "Stamped $dir as version $version"
