// Tests for the plugin hooks. Run: node --test tests/hooks.test.mjs
import { test } from "node:test";
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { mkdtempSync, mkdirSync, writeFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const guard = join(root, "scripts", "hooks", "pre-tool-guard.mjs");
const gate = join(root, "scripts", "hooks", "stop-verify-gate.mjs");

// Every test gets a throwaway home folder so approvals never touch the real one.
const fakeHome = mkdtempSync(join(tmpdir(), "devgio-home-"));
const homeEnv = { HOME: fakeHome, USERPROFILE: fakeHome };

function run(script, input, env = {}, args = []) {
  return spawnSync(process.execPath, [script, ...args], {
    input: typeof input === "string" ? input : JSON.stringify(input),
    encoding: "utf8",
    env: { ...process.env, DEVGIO_STOP_GATE: "", ...homeEnv, ...env },
  });
}

const blocked = [
  ["edit .env", { tool_name: "Edit", tool_input: { file_path: "/app/.env" } }],
  ["write .env.production", { tool_name: "Write", tool_input: { file_path: "C:\\app\\.env.production" } }],
  ["write private key", { tool_name: "Write", tool_input: { file_path: "/home/u/.ssh/id_ed25519" } }],
  ["edit pem", { tool_name: "Edit", tool_input: { file_path: "certs/server.pem" } }],
  ["curl -k", { tool_name: "Bash", tool_input: { command: "curl -k https://example.com" } }],
  ["curl --insecure", { tool_name: "Bash", tool_input: { command: "curl --insecure -o x https://e.com" } }],
  ["node tls off", { tool_name: "Bash", tool_input: { command: "NODE_TLS_REJECT_UNAUTHORIZED=0 npm i" } }],
  ["rm -rf /", { tool_name: "Bash", tool_input: { command: "rm -rf /" } }],
  ["rm -rf ~", { tool_name: "Bash", tool_input: { command: "rm -rf ~" } }],
  ["rm -fr *", { tool_name: "Bash", tool_input: { command: "rm -fr *" } }],
  ["rm -rf ~/", { tool_name: "Bash", tool_input: { command: "rm -rf ~/" } }],
  ["rm -rf $HOME/", { tool_name: "Bash", tool_input: { command: "rm -rf $HOME/" } }],
  ["rm -r -f /", { tool_name: "Bash", tool_input: { command: "rm -r -f /" } }],
  ["rm long flags", { tool_name: "Bash", tool_input: { command: "rm --recursive --force /" } }],
  ["sudo rm after &&", { tool_name: "Bash", tool_input: { command: "cd x && sudo rm -rf /*" } }],
  ["curl -sk", { tool_name: "Bash", tool_input: { command: "curl -sk https://example.com" } }],
  ["Remove-Item drive root", { tool_name: "PowerShell", tool_input: { command: "Remove-Item -Recurse -Force C:\\" } }],
  ["Remove-Item home", { tool_name: "PowerShell", tool_input: { command: "Remove-Item $env:USERPROFILE -Recurse" } }],
  ["cmd rd /s C:", { tool_name: "Bash", tool_input: { command: "cmd /c rd /s /q C:\\" } }],
  ["Remove-Item ~\\*", { tool_name: "PowerShell", tool_input: { command: "Remove-Item -Recurse ~\\*" } }],
  ["quoted $HOME", { tool_name: "Bash", tool_input: { command: 'rm -rf "$HOME"/' } }],
  ["gci pipeline", { tool_name: "PowerShell", tool_input: { command: "Get-ChildItem C:\\ | Remove-Item -Recurse" } }],
];
const allowed = [
  ["edit .env.example", { tool_name: "Write", tool_input: { file_path: "/app/.env.example" } }],
  ["edit normal file", { tool_name: "Edit", tool_input: { file_path: "src/environment.ts" } }],
  ["read-only tool", { tool_name: "Read", tool_input: { file_path: "/app/.env" } }],
  ["rm build dir", { tool_name: "Bash", tool_input: { command: "rm -rf ./dist node_modules" } }],
  ["normal curl", { tool_name: "Bash", tool_input: { command: "curl -fsSL https://example.com" } }],
  ["curl with -k in url", { tool_name: "Bash", tool_input: { command: "curl https://example.com/a-k" } }],
  ["git rm -rf build", { tool_name: "Bash", tool_input: { command: "git rm -rf build/" } }],
  ["rm -rf ~/project/tmp", { tool_name: "Bash", tool_input: { command: "rm -rf ~/project/tmp" } }],
  ["Remove-Item folder", { tool_name: "PowerShell", tool_input: { command: "Remove-Item -Recurse -Force .\\dist" } }],
  ["edit .env.ts", { tool_name: "Edit", tool_input: { file_path: "app/.env.ts" } }],
  ["edit .env.local.example", { tool_name: "Write", tool_input: { file_path: ".env.local.example" } }],
  ["write public key", { tool_name: "Write", tool_input: { file_path: "keys/id_rsa.pub" } }],
  ["curl --keepalive-time", { tool_name: "Bash", tool_input: { command: "curl --keepalive-time 5 https://e.com" } }],
];

for (const [label, input] of blocked) {
  test(`guard blocks: ${label}`, () => {
    const r = run(guard, input);
    assert.equal(r.status, 2, r.stderr);
    assert.match(r.stderr, /DevGio guard blocked/);
  });
}
for (const [label, input] of allowed) {
  test(`guard allows: ${label}`, () => assert.equal(run(guard, input).status, 0));
}
test("guard fails open on malformed input", () => assert.equal(run(guard, "not json").status, 0));

function withProject(config, fn) {
  const dir = mkdtempSync(join(tmpdir(), "devgio-"));
  try {
    if (config) {
      mkdirSync(join(dir, ".devgio"));
      writeFileSync(join(dir, ".devgio", "stop-gate.json"), JSON.stringify(config));
    }
    fn(dir);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
}
const approve = (dir) => assert.equal(run(gate, "", {}, ["--approve", dir]).status, 0);
const FAIL = { commands: ['node -e "process.exit(3)"'] };
const PASS = { commands: ['node -e "process.exit(0)"'] };

test("stop gate is a no-op without opt-in", () =>
  withProject(null, (dir) => {
    writeFileSync(join(dir, "package.json"), JSON.stringify({ scripts: { test: "exit 1" } }));
    assert.equal(run(gate, { cwd: dir }, { CLAUDE_PROJECT_DIR: dir }).status, 0);
  }));

test("stop gate ignores a repo config the user has not approved", () =>
  withProject(FAIL, (dir) => {
    const r = run(gate, { cwd: dir }, { CLAUDE_PROJECT_DIR: dir });
    assert.equal(r.status, 0);
    assert.match(r.stderr, /not approved/);
  }));

test("stop gate blocks on a failing approved command", () =>
  withProject(FAIL, (dir) => {
    approve(dir);
    const r = run(gate, { cwd: dir }, { CLAUDE_PROJECT_DIR: dir });
    assert.equal(r.status, 2);
    assert.match(r.stderr, /failed \(exit 3\)/);
  }));

test("stop gate approval is revoked when the config changes", () =>
  withProject(PASS, (dir) => {
    approve(dir);
    writeFileSync(join(dir, ".devgio", "stop-gate.json"), JSON.stringify(FAIL));
    const r = run(gate, { cwd: dir }, { CLAUDE_PROJECT_DIR: dir });
    assert.equal(r.status, 0);
    assert.match(r.stderr, /not approved/);
  }));

test("stop gate passes when approved commands pass", () =>
  withProject(PASS, (dir) => {
    approve(dir);
    assert.equal(run(gate, { cwd: dir }, { CLAUDE_PROJECT_DIR: dir }).status, 0);
  }));

test("stop gate env opt-in runs package.json scripts only", () =>
  withProject(null, (dir) => {
    writeFileSync(join(dir, "package.json"), JSON.stringify({ scripts: { test: 'node -e "process.exit(4)"' } }));
    const r = run(gate, { cwd: dir }, { CLAUDE_PROJECT_DIR: dir, DEVGIO_STOP_GATE: "1" });
    assert.equal(r.status, 2, r.stderr);
  }));

test("stop gate never blocks twice (stop_hook_active)", () =>
  withProject(FAIL, (dir) => {
    approve(dir);
    assert.equal(run(gate, { cwd: dir, stop_hook_active: true }, { CLAUDE_PROJECT_DIR: dir }).status, 0);
  }));

test.after(() => rmSync(fakeHome, { recursive: true, force: true }));

const start = join(root, "scripts", "hooks", "session-start.mjs");
test("session start injects the routing brief", () => {
  const r = run(start, { hook_event_name: "SessionStart", source: "startup" });
  assert.equal(r.status, 0);
  const out = JSON.parse(r.stdout);
  assert.equal(out.hookSpecificOutput.hookEventName, "SessionStart");
  assert.match(out.hookSpecificOutput.additionalContext, /devgio-agentkit:devgio-agentkit/);
});
test("session start can be turned off", () => {
  const r = run(start, {}, { DEVGIO_AUTOLOAD: "0" });
  assert.equal(r.status, 0);
  assert.equal(r.stdout, "");
});
