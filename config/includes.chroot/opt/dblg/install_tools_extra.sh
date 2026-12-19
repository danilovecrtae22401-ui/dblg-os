#!/usr/bin/env bash
# Ferramentas pesadas/opcionais — rode na VM já instalada, com internet. Uso: sudo ./install_tools_extra.sh
set -u
echo "[DBLG] Uso exclusivo em VM/CTF/alvos autorizados."
export PIPX_HOME=/opt/pipx PIPX_BIN_DIR=/usr/local/bin
apt-get update && apt-get install -y git pipx ruby ruby-dev build-essential libcurl4-openssl-dev libxml2 libxml2-dev libxslt1-dev zlib1g-dev
# Sherlock (OSINT de usernames)
pipx install sherlock-project || pip install --break-system-packages sherlock-project
# theHarvester
git clone --depth 1 https://github.com/laramies/theHarvester /opt/theHarvester && pipx install /opt/theHarvester
# recon-ng
git clone --depth 1 https://github.com/lanmaster53/recon-ng /opt/recon-ng && pip install --break-system-packages -r /opt/recon-ng/REQUIREMENTS \
  && ln -sf /opt/recon-ng/recon-ng /usr/local/bin/recon-ng
# WPScan
gem install wpscan
# Metasploit (instalador oficial Rapid7 — opcional, ~1,5 GB; descomente se quiser)
# curl -fsSL https://raw.githubusercontent.com/rapid7/metasploit-omnibus/master/config/templates/metasploit-framework-wrappers/msfupdate.erb > /tmp/msfinstall && chmod +x /tmp/msfinstall && /tmp/msfinstall
# fastfetch (se disponível no apt do seu Debian)
apt-get install -y fastfetch || true
echo "[DBLG] Concluído."
