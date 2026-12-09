#!/usr/bin/env node
// DevGio AgentKit PreToolUse guard.
// Blocks (exit 2) edits to secret/key files, TLS-verification bypasses and
// recursive deletes of root/home/wildcard paths. Everything else passes (exit 0).
// Fails open on malformed input so a hook bug never bricks a session.
// This is a seatbelt, not a sandbox: keep permissions.deny rules as well.

import { readFileSync } from "node:fs";

const SECRET_PATH = /(^|[\\/])\.env(\.[^\\/]*)?$|(^|[\\/])id_(rsa|ed25519|ecdsa|dsa)(\.pub)?$|\.(pem|key|p12|pfx)$/i;
const SECRET_ALLOW = /\.env(\.[\w-]+)*\.(example|sample|template|dist)$|\.env\.(ts|tsx|js|mjs|cjs|d\.ts)$|\.pub$/i;
const TLS_BYPASS = [
  /\bcurl\b[^|;&]*\s(-[a-zA-Z]*k[a-zA-Z]*|--insecure)(\s|$)/,
  /\bwget\b[^|;&]*--no-check-certificate/i,
  /-SkipCertificateCheck\b/i,
  /NODE_TLS_REJECT_UNAUTHORIZED\s*=\s*['"]?0/i,
  /\bgit\b[^|;&]*http\.sslVerify\s*=?\s*false/i,
  /PYTHONHTTPSVERIFY\s*=\s*['"]?0/i,
];
// Targets that must never be deleted recursively: filesystem root, home, bare wildcard, drive roots.
const DANGEROUS_TARGET = /^(\/\*?|~([\\/]\*?)?|\$\{?HOME\}?([\\/]\*?)?|\$env:(USERPROFILE|HOMEDRIVE|SystemDrive)([\\/]\*?)?|\*|[A-Za-z]:([\\/]\*?)?)$/i;
const PS_LISTERS = /^(get-childitem|gci|ls|dir)$/i;

function segments(cmd) {
  return cmd.split(/&&|\|\||[;|\n]/).map((s) => s.trim()).filter(Boolean);
}

function tokens(segment) {
  return segment.split(/\s+/).map((t) => t.replace(/["']/g, ""));
}

function isRecursivePsDelete(t) {
  return /^(remove-item|ri|rm|del|rd|rmdir|erase)$/i.test(t[0] || "") && t.slice(1).some((a) => /^-r(ecurse)?$/i.test(a) || /^\/s$/i.test(a));
}

export function isDangerousDelete(cmd) {
  // PowerShell pipeline: Get-ChildItem C:\ | Remove-Item -Recurse
  const pipes = cmd.split("|").map((s) => tokens(s.trim()));
  for (let i = 1; i < pipes.length; i++) {
    const prev = pipes[i - 1];
    if (PS_LISTERS.test(prev[0] || "") && prev.slice(1).some((a) => !a.startsWith("-") && DANGEROUS_TARGET.test(a)) && isRecursivePsDelete(pipes[i])) return true;
  }
  for (const seg of segments(cmd)) {
    let t = tokens(seg);
    while (t.length && /^(sudo|doas|command|builtin|exec|cmd|cmd\.exe|\/c|\/k)$/i.test(t[0])) t = t.slice(1);
    if (!t.length) continue;
    const head = t[0].toLowerCase();
    const args = t.slice(1);
    if (head === "rm") {
      const recursive = args.some((a) => /^-[a-zA-Z]*[rR]/.test(a) || a === "--recursive");
      if (recursive && args.some((a) => !a.startsWith("-") && DANGEROUS_TARGET.test(a))) return true;
    } else if (/^(remove-item|ri|del|rd|rmdir|erase)$/.test(head)) {
      const recursive = args.some((a) => /^-r(ecurse)?$/i.test(a) || /^\/s$/i.test(a));
      if (recursive && args.some((a) => !/^[-/]/.test(a) && DANGEROUS_TARGET.test(a))) return true;
      if (recursive && args.some((a) => /^[A-Za-z]:[\\/]?\*?$/.test(a))) return true;
    }
  }
  return false;
}

function block(reason) {
  process.stderr.write(`DevGio guard blocked this action: ${reason}\n`);
  process.exit(2);
}

export function evaluate(data) {
  const input = (data && data.tool_input) || {};
  const tool = (data && data.tool_name) || "";
  const path = input.file_path || input.path || input.notebook_path || "";
  if (/^(Edit|Write|MultiEdit|NotebookEdit)$/.test(tool) && path && SECRET_PATH.test(path) && !SECRET_ALLOW.test(path)) {
    return "editing secret or private-key files is not allowed. Use environment variables or a secret manager.";
  }
  const cmd = input.command || "";
  if (cmd) {
    if (TLS_BYPASS.some((re) => re.test(cmd))) return "disabling TLS certificate verification is not allowed.";
    if (isDangerousDelete(cmd)) return "recursive delete of a root, home or wildcard path is not allowed.";
  }
  return null;
}

const isMain = process.argv[1] && import.meta.url.endsWith(process.argv[1].replace(/\\/g, "/").split("/").pop());
if (isMain) {
  let raw = "";
  try {
    raw = readFileSync(0, "utf8");
  } catch {
    process.exit(0);
  }
  let data;
  try {
    data = JSON.parse(raw || "{}");
  } catch {
    process.exit(0);
  }
  const reason = evaluate(data);
  if (reason) block(reason);
  process.exit(0);
}
