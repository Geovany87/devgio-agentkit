#!/usr/bin/env node
// DevGio AgentKit SessionStart hook: adds a short routing brief to every session
// so the router skill and the right agents are used automatically whenever the
// user asks to create, build, design, fix, price or review something.
// Turn it off with DEVGIO_AUTOLOAD=0. Prints JSON; never blocks; fails open.

export const BRIEF = `<devgio-agentkit>
DevGio AgentKit is installed. Apply it automatically, without waiting to be asked:
- When the user asks to create, build, design, fix, review, price, research or ship anything, load the \`devgio-agentkit:devgio-agentkit\` skill first, triage the request (Fast, Standard or Blueprint) and hand each part to the matching \`devgio-agentkit:*\` agent. Use \`devgio-agentkit:studio-director-orchestrator\` when two or more specialties are involved.
- Never build on main: plan, use a git worktree, test first, and verify with fresh command output before saying done.
- Every logo ships with a 12x12 Logo Design Blueprint and a Licensing and Rights Check. Every quote shows Puerto Rico and US mainland tiers.
- Legal, tax and compliance notes are general information, not legal advice. Outreach is drafts only; never send.
- One-line edits and quick questions skip the process. If Superpowers is installed, its process skills take precedence for workflow steps.
</devgio-agentkit>`;

const isMain = process.argv[1] && import.meta.url.endsWith(process.argv[1].replace(/\\/g, "/").split("/").pop());
if (isMain) {
  if (process.env.DEVGIO_AUTOLOAD === "0") process.exit(0);
  process.stdout.write(
    JSON.stringify({ hookSpecificOutput: { hookEventName: "SessionStart", additionalContext: BRIEF } })
  );
  process.exit(0);
}
