#!/usr/bin/env bash
# DBLG OS — Menu tático Sherlockers (educacional; VM/CTF/alvos autorizados)
R=$'\e[38;2;179;0;0m'; A=$'\e[38;2;245;166;35m'; C=$'\e[38;2;0;229;255m'; N=$'\e[0m'; B=$'\e[1m'
LOGDIR="$HOME/dblg/logs"; mkdir -p "$LOGDIR" "$HOME/dblg/notas" "$HOME/dblg/relatorios"
AVISO="Uso exclusivo em VM/CTF/alvos autorizados — Código Sherlockers"

banner() { clear
  echo -e "${R}${B}  ____  ____  _     ____   ${A}SHERLOCKERS // DBLG OS${N}"
  echo -e "${R}${B} |  _ \\| __ )| |   / ___|  ${C}VERITAS • DATA • SILENTIUM${N}"
  echo -e "${R}${B} | | | |  _ \\| |  | |  _   ${N}D:Mentalista B:Kitsune L:Bravo G:Vigia"
  echo -e "${R}${B} |____/|____/|_____\\____|  ${A}${AVISO}${N}\n"; }

aviso() { echo -e "${R}${B}[!] ${AVISO}${N}"
  echo -e "${A}    Acesso a sistemas de terceiros sem autorização é crime (Lei 12.737/2012).${N}"
  read -rp "    Confirmo que o alvo é meu/laboratório/CTF autorizado [s/N]: " ok
  [[ "$ok" =~ ^[sSyY]$ ]]; }

# run_tool <binário> <dica de uso>
run_tool() { local bin="$1" hint="$2"
  command -v "$bin" >/dev/null || { echo -e "${R}'$bin' não instalado.${N} (veja /opt/dblg/install_tools_extra.sh)"; read -rp "ENTER..."; return; }
  aviso || { echo "Cancelado."; sleep 1; return; }
  echo -e "${C}Uso: ${hint}${N}"; read -rep "[DBLG] $bin " args
  local log="$LOGDIR/$(date +%F_%H%M%S)_${bin}.log"
  echo "# $(date -Is) $bin $args" | tee "$log"
  eval "$bin $args" 2>&1 | tee -a "$log"; echo -e "${A}Log: $log${N}"; read -rp "ENTER..."; }

menu() { local title="$1"; shift; local -a items=("$@")
  while true; do banner; echo -e "${A}${B}== $title ==${N}"
    local i=1; for it in "${items[@]}"; do echo -e " ${C}[$i]${N} ${it%%|*}"; ((i++)); done; echo -e " ${R}[0]${N} Voltar"
    read -rp "> " c; [[ "$c" == 0 ]] && return
    if [[ "$c" =~ ^[0-9]+$ ]] && (( c>=1 && c<=${#items[@]} )); then
      IFS='|' read -r _ bin hint <<<"${items[c-1]}"; run_tool "$bin" "$hint"; fi
  done; }

mod_D() { menu "[D] MENTALISTA — OSINT e análise" \
  "whois|whois|dominio.lab" "dig|dig|+short dominio.lab" "nslookup|nslookup|dominio.lab" "dnsrecon|dnsrecon|-d dominio.lab" \
  "exiftool|exiftool|arquivo.jpg" "strings|strings|arquivo.bin" "jq|jq|. arquivo.json" "curl|curl|-sI https://alvo.lab" \
  "Sherlock (usernames)|sherlock|usuario" "theHarvester|theHarvester|-d dominio.lab -b duckduckgo" "recon-ng|recon-ng|"; }
mod_B() { menu "[B] KITSUNE — Evidências e forense de arquivos" \
  "exiftool|exiftool|evidencia.jpg" "binwalk|binwalk|-e firmware.bin" "foremost|foremost|-i imagem.dd -o ~/dblg/evidencias/out" \
  "steghide|steghide|info imagem.jpg" "strings|strings|-n 8 arquivo"; 
  # extra fixo do módulo
  }
mod_L() { menu "[L] BRAVO — Rede / laboratório passivo" \
  "tcpdump (passivo)|tcpdump|-i any -nn -c 50" "wireshark|wireshark|" "nmap (SÓ LAB)|nmap|-sV 192.168.56.0/24" \
  "ip (iproute2)|ip|-br addr" "netstat/net-tools|netstat|-tulpn" "traceroute|traceroute|alvo.lab"; }
mod_G() { menu "[G] VIGIA — Web/Lab e suporte" \
  "nikto|nikto|-h http://alvo.lab" "dirb|dirb|http://alvo.lab" "gobuster|gobuster|dir -u http://alvo.lab -w /usr/share/dirb/wordlists/common.txt" \
  "whatweb|whatweb|http://alvo.lab" "wpscan (extra)|wpscan|--url http://alvo.lab" "sqlmap (SÓ LAB)|sqlmap|-u 'http://alvo.lab/?id=1' --batch" \
  "john|john|--wordlist=lista.txt hashes.txt" "hashcat|hashcat|-m 0 hashes.txt lista.txt" "hydra (LAB)|hydra|-l user -P lista.txt ssh://alvo.lab"; }

notas() { banner; local f="$HOME/dblg/notas/notas_$(date +%F).md"; [ -f "$f" ] || echo "# Notas DBLG — $(date +%F)" > "$f"; ${EDITOR:-nano} "$f"; }
logs()  { banner; echo -e "${A}Logs:${N}"; ls -lt "$LOGDIR" | head -20; echo -e "\n${A}Relatórios:${N}"; ls -lt "$HOME/dblg/relatorios" | head
  read -rp "Gerar relatório markdown a partir dos logs de hoje? [s/N] " r
  if [[ "$r" =~ ^[sS]$ ]]; then f="$HOME/dblg/relatorios/relatorio_$(date +%F_%H%M).md"; { echo "# Relatório DBLG — $(date -Is)"; echo "Escopo: VM/CTF/autorizado"; for l in "$LOGDIR"/$(date +%F)*; do [ -f "$l" ] && { echo -e "\n## $(basename "$l")"; echo '```'; head -100 "$l"; echo '```'; }; done; } > "$f"; echo "Criado: $f"; fi
  read -rp "ENTER..."; }
etica() { banner; cat <<EOT
${R}${B}AVISO LEGAL / ÉTICA${N}
 • Uso exclusivo em VM, laboratório, CTF ou alvos com AUTORIZAÇÃO escrita.
 • Proibido atacar redes da escola, de terceiros ou qualquer sistema sem permissão.
 • Lei 12.737/2012 (invasão de dispositivo) e LGPD (Lei 13.709/2018) se aplicam.
 • Remasterização educacional baseada em Debian; sem vínculo com Kali/Ubuntu.
 ${C}VERITAS • DATA • SILENTIUM${N}
EOT
  read -rp "ENTER..."; }

main() { while true; do banner
  echo -e " ${C}[D]${N} Mentalista (OSINT)   ${C}[B]${N} Kitsune (Evidências/Forense)"
  echo -e " ${C}[L]${N} Bravo (Rede passiva) ${C}[G]${N} Vigia (Web/Lab)"
  echo -e " ${A}[N]${N} Notas  ${A}[R]${N} Logs/Relatórios  ${A}[A]${N} Aviso Legal/Ética  ${R}[S]${N} Sair"
  read -rp "> " o; case "${o^^}" in D) mod_D;; B) mod_B;; L) mod_L;; G) mod_G;; N) notas;; R) logs;; A) etica;; S|0) clear; exit 0;; esac; done; }

if [[ "$1" == "--modulo" ]]; then case "${2^^}" in D) mod_D;; B) mod_B;; L) mod_L;; G) mod_G;; *) echo "Módulo inválido (D|B|L|G)"; exit 1;; esac; else main; fi
