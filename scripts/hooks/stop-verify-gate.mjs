#!/usr/bin/env node
// DevGio AgentKit Stop gate (opt-in, approved by the user, never by the repo).
//
// A repository cannot switch this gate on by itself. It runs only when:
//   1. the project has `.devgio/stop-gate.json` AND you approved that exact file:
//        node <plugin>/scripts/hooks/stop-verify-gate.mjs --approve [projectDir]
//      Approval stores the project path and the file's SHA-256 in
//      ~/.devgio/stop-gate-approved.json. Editing the file revokes approval.
//   2. or you set DEVGIO_STOP_GATE=1 in your own environment; then only the
//      package.json scripts typecheck, lint and test run (no repo commands).
//
// `.devgio/stop-gate.json` example:
//   { "commands": ["npm run typecheck", "npm run lint", "npm test"], "timeoutSeconds": 240 }
//
// Loop safety: exits 0 when stop_hook_active is true, so it blocks at most once
// per turn. Time budget is capped below the 300 s hook timeout. Each git
// worktree is its own folder, so approve the config once per worktree.

import { readFileSync, writeFileSync, existsSync, mkdirSync } from "node:fs";
import { join, resolve, dirname } from "node:path";
import { homedir } from "node:os";
import { createHash } from "node:crypto";
import { spawnSync } from "node:child_process";

const APPROVALS = join(homedir(), ".devgio", "stop-gate-approved.json");
const MAX_SECONDS = 280;

const sha256 = (text) => createHash("sha256").update(text).digest("hex");
const keyFor = (dir) => resolve(dir).replace(/\\/g, "/").toLowerCase();

function readApprovals() {
  try {
    return JSON.parse(readFileSync(APPROVALS, "utf8"));
  } catch {
    return {};
  }
}

if (process.argv[2] === "--approve") {
  const dir = resolve(process.argv[3] || process.cwd());
  const cfg = join(dir, ".devgio", "stop-gate.json");
  if (!existsSync(cfg)) {
    console.error(`No ${cfg} to approve.`);
    process.exit(1);
  }
  const text = readFileSync(cfg, "utf8");
  JSON.parse(text); // must be valid JSON
  const approvals = readApprovals();
  approvals[keyFor(dir)] = sha256(text);
  mkdirSync(join(homedir(), ".devgio"), { recursive: true });
  writeFileSync(APPROVALS, JSON.stringify(approvals, null, 2) + "\n");
  console.log(`Approved stop gate for ${dir}:\n${text}`);
  process.exit(0);
}

function readStdin() {
  try {
    return JSON.parse(readFileSync(0, "utf8") || "{}");
  } catch {
    return {};
  }
}

const payload = readStdin();
if (payload.stop_hook_active === true) process.exit(0);

// Prefer the session's current folder (a worktree, when builders use one) and walk
// up to the nearest folder that holds .devgio/stop-gate.json or package.json.
function findProjectDir(start) {
  let dir = resolve(start);
  for (;;) {
    if (existsSync(join(dir, ".devgio", "stop-gate.json")) || existsSync(join(dir, "package.json"))) return dir;
    const parent = dirname(dir);
    if (parent === dir) return resolve(start);
    dir = parent;
  }
}
const projectDir = findProjectDir(payload.cwd || process.env.CLAUDE_PROJECT_DIR || process.cwd());
const configPath = join(projectDir, ".devgio", "stop-gate.json");

let commands = [];
let timeoutSeconds = 240;

if (existsSync(configPath)) {
  const text = readFileSync(configPath, "utf8");
  if (readApprovals()[keyFor(projectDir)] !== sha256(text)) {
    process.stderr.write(
      `DevGio stop gate: ${configPath} is not approved (or changed since approval); skipping. ` +
        `Review it, then run: node "${process.argv[1]}" --approve "${projectDir}"\n`
    );
    process.exit(0);
  }
  try {
    const cfg = JSON.parse(text);
    if (Array.isArray(cfg.commands)) commands = cfg.commands.filter((c) => typeof c === "string" && c.trim());
    if (Number.isFinite(cfg.timeoutSeconds)) timeoutSeconds = cfg.timeoutSeconds;
  } catch {
    process.stderr.write("DevGio stop gate: .devgio/stop-gate.json is not valid JSON; skipping.\n");
    process.exit(0);
  }
} else if (process.env.DEVGIO_STOP_GATE === "1") {
  const pkgPath = join(projectDir, "package.json");
  if (existsSync(pkgPath)) {
    try {
      const scripts = JSON.parse(readFileSync(pkgPath, "utf8")).scripts || {};
      for (const s of ["typecheck", "lint", "test"]) if (scripts[s]) commands.push(`npm run ${s} --silent`);
    } catch {
      /* ignore */
    }
  }
} else {
  process.exit(0);
}
if (commands.length === 0) process.exit(0);

timeoutSeconds = Math.min(Math.max(timeoutSeconds, 1), MAX_SECONDS);
const deadline = Date.now() + timeoutSeconds * 1000;
for (const command of commands) {
  const remaining = deadline - Date.now();
  if (remaining <= 0) {
    process.stderr.write("DevGio stop gate: time budget used up; remaining checks skipped.\n");
    process.exit(0);
  }
  const res = spawnSync(command, {
    cwd: projectDir,
    shell: true,
    encoding: "utf8",
    timeout: remaining,
    maxBuffer: 16 * 1024 * 1024,
    windowsHide: true,
  });
  if (res.status !== 0) {
    const why = res.error ? res.error.code || res.error.message : `exit ${res.status ?? "signal " + res.signal}`;
    const tail = `${res.stdout || ""}${res.stderr || ""}`.trim().split("\n").slice(-25).join("\n");
    process.stderr.write(
      `DevGio stop gate: \`${command}\` failed (${why}). Fix it before finishing, or tell the user why it cannot pass.\n${tail}\n`
    );
    process.exit(2);
  }
}
process.exit(0);
