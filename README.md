# Claude FDE Playbook

**Would you let an agent spend ₹2,499 when the shopper approved ₹2,400 but set a ₹2,500 budget?**

A spending limit and approval for a specific order answer different questions. This playbook uses that distinction to practice forward deployed engineering, from the first customer conversation to a decision about expanding a pilot.

[Official Claude Forward Deployed Engineer path](https://anthropic-partners.skilljar.com/path/claude-fde) · [Pilot template](PILOT.md) · [Python lab](lab.py) · [Claude evaluation exercise](EVALS.md)

Independent companion by [Satya7745](https://github.com/Satya7745). The course titles, links and approximate times follow Anthropic’s path overview. The examples and exercises are original. Partner access may be required for the official material. Everything in the offline lab runs without an account.

## Start an interactive AI tutoring session

[Open SKILL.md](SKILL.md) · [Save the raw file](https://raw.githubusercontent.com/Satya7745/claude-fde-playbook/main/SKILL.md) · [Download the repository ZIP](https://github.com/Satya7745/claude-fde-playbook/archive/refs/heads/main.zip)

**Chat with file uploads** — Save the raw file as `SKILL.md`, attach it to a new chat and send the starter below. If attachments are unavailable, paste the full file followed by the starter. A link alone works only if your assistant can read it.

> Use the attached SKILL.md as my FDE tutor. I have 30 minutes a day for two weeks. Start my diagnostic now. Ask one question at a time and wait for my answer. At the end of each session give me a checkpoint.

**Agent Skills hosts** — Put `SKILL.md` inside a folder named `claude-fde-playbook` in your host's skills directory. If using the repository ZIP, extract it and remove the `-main` suffix from the folder name. For hosts that accept a skill ZIP, zip the named folder with SKILL.md directly inside it. Enable the skill using the host's own controls. The single file contains the full text-based practice flow.

| Say this | What the tutor does |
| --- | --- |
| “Teach 8” | Explain MCP through a lookup design and a tenant isolation challenge |
| “Lab” | Ask for decisions on 11 order variations, with or without Python |
| “Customer” | Play an operations lead while you discover requirements |
| “Capstone” | Grade your pilot proposal and challenge your launch decision |
| “Interview” | Ask five questions, probe assumptions and score your defense |
| “Save” | Produce a private JSON progress record |
| “Resume” + your record | Recover progress in a new conversation with the same skill |

Keep your checkpoint private. It tracks practice, not official course credit. The file contains teaching notes and scoring keys, so try the exercises before reading ahead.

## Try it in five minutes

```bash
git clone https://github.com/Satya7745/claude-fde-playbook.git
cd claude-fde-playbook
python lab.py
```

Use Python 3.9+ with the standard library. On systems where Python 3 is called `python3`, use `python3 lab.py`. Expect **11/11 passed**. These are policy checks with synthetic inputs. No Claude request or real payment occurs.

| Change after approval | What the lab does | Why |
| --- | --- | --- |
| Price rises to ₹2,499 | ASK_AGAIN | The shopper approved an exact total |
| Price falls to ₹2,299 | ASK_AGAIN | The same rule applies in both directions |
| Seller changes at the same price | ASK_AGAIN | The counterparty changed |
| Payment times out | RECONCILE | The provider may already have charged the shopper |

**Your first change:** Let a shopper explicitly opt into a lower price for the same seller and item. Add tests for opt-in, absent consent and a seller swap. Keep the original 11 cases passing under the default policy.

The exercise assumes trusted payment state and approval inputs for one order. A production integration also needs identity checks, approval expiry, concurrency controls and an idempotent payment service.

## Learning roadmap

The self-paced path is about **9.5 hours** for software builders who work with customers. The overview lists 11 items. The partner progress widget lists 10 and omits the external model selection tutorial. This guide follows the full outline. If you completed the Claude Developer path, the overview identifies nine shared courses and about 100 minutes of additional study.

### 1–4 · Core

| Course | Approx. minutes | Practice task |
| --- | ---: | --- |
| 1 · [AI Capabilities and Limitations](https://anthropic-partners.skilljar.com/path/claude-fde/ai-capabilities-and-limitations) | 60 | Explain to a shopper why a timeout leaves payment status unknown. |
| 2 · [AI Fluency for Builders](https://anthropic-partners.skilljar.com/path/claude-fde/ai-fluency-for-builders) | 45 | Apply the four Ds. Delegate the explanation, describe the output, discern errors and exercise diligence by assigning an owner. |
| 3 · [Claude Platform and Model Foundations](https://anthropic-partners.skilljar.com/path/claude-fde/claude-platform-model-foundations) | 60 | Document the interface, enabled features, model and minimum order context. |
| 4 · [Choosing the right Claude model](https://academy.claude.com/tutorials/choosing-the-right-claude-model) | 10 | Compare two models on the same six cases. Record correctness, latency and usage. |

### 5–9 · Build the prototype

| Course | Approx. minutes | Practice task |
| --- | ---: | --- |
| 5 · [Claude Platform 101](https://anthropic-partners.skilljar.com/path/claude-fde/claude-platform-101) | 90 | Sketch an agent loop that reads a quote, checks policy, explains the result and stops after a bounded number of calls. |
| 6 · [Claude Code 101](https://anthropic-partners.skilljar.com/path/claude-fde/claude-code-101) | 60 | Ask Claude Code to explain the decision order in the lab, then propose a test for an invalid price. |
| 7 · [Claude Code in action](https://anthropic-partners.skilljar.com/path/claude-fde/claude-code-in-action) | 60 | Limit edits to the lab, require a test run and review the diff before accepting changes. |
| 8 · [Introduction to Model Context Protocol](https://anthropic-partners.skilljar.com/path/claude-fde/introduction-to-model-context-protocol) | 60 | Design a read-only quote tool, a policy resource and a review prompt. Specify the missing-quote response. |
| 9 · [Introduction to agent skills](https://anthropic-partners.skilljar.com/path/claude-fde/introduction-to-agent-skills) | 30 | Turn the explanation instructions into a reusable skill. Test when it should and should not activate. |

### 10–11 · Deliver the pilot

| Course | Approx. minutes | Practice task |
| --- | ---: | --- |
| 10 · [Delivery Methodology](https://anthropic-partners.skilljar.com/path/claude-fde/delivery-methodology) | 40 | Fill in the [pilot plan](PILOT.md). Agree on baseline, first release, success measures and stop conditions. |
| 11 · [Driving enterprise adoption of Claude](https://anthropic-partners.skilljar.com/path/claude-fde/driving-enterprise-adoption-of-claude) | 60 | Choose five initial users, schedule feedback and define the evidence needed before adding a second workflow. |

## Credentials and further study

Completing the learning path and earning a certification are separate steps. The overview recommends **Claude Certified Developer – Foundations** next.

| Goal | Official links |
| --- | --- |
| Prepare for Foundations | [Prep courses, about 13 hours](https://anthropic-partners.skilljar.com/path/claude-certified-developer-foundations) · [Exam guide and registration](https://anthropic-partners.skilljar.com/claude-certified-developer-foundations-certification) |
| Operate production agents | [Developer – Professional prep](https://anthropic-partners.skilljar.com/path/claude-certified-developer-professional) · [Certification](https://anthropic-partners.skilljar.com/claude-certified-developer-professional-certification) |
| Lead solution design | [Architect – Professional prep](https://anthropic-partners.skilljar.com/path/claude-certified-architect-professional) |
| Deploy and govern Claude Code | [Claude Code partner badge](https://anthropic-partners.skilljar.com/path/partner-badge-claude-code) · About 12 hours of courses plus a capstone and assessment |

### Optional resources outside the path

- [Introduction to subagents](https://anthropic-partners.skilljar.com/introduction-to-subagents) · 4 lessons on splitting parallel work
- [Building effective human-agent teams (beta)](https://anthropic-partners.skilljar.com/building-effective-human-agent-teams-beta) · 6 lessons on dividing responsibilities
- [Deployment Architecture](https://anthropic-partners.skilljar.com/path/partner-badge-claude-code/deployment-architecture) · Deployment options and data residency
- [The AI-native SDLC playbook](https://anthropic-partners.skilljar.com/the-ai-native-sdlc-playbook) · 14 lessons on development workflows and verification
- [Building with the Claude API](https://anthropic-partners.skilljar.com/claude-with-the-anthropic-api) · 75 lessons
- [Claude with Amazon Bedrock](https://anthropic-partners.skilljar.com/claude-in-amazon-bedrock) · 73 lessons
- [Claude with Google Cloud’s Vertex AI](https://anthropic-partners.skilljar.com/claude-with-google-vertex) · 75 lessons

For public study material, see [Anthropic’s educational notebooks](https://github.com/anthropics/courses). For a larger example of agentic commerce, explore [CartPilot](https://github.com/Satya7745/cartpilot-agentic-commerce).

## Contribute a failure case

[Open an issue](https://github.com/Satya7745/claude-fde-playbook/issues) with a synthetic order, the expected action and the reason. Leave out customer records, credentials and private course content.

Star this repo to save it. Watch it for updates or [follow Satya on GitHub](https://github.com/Satya7745).
