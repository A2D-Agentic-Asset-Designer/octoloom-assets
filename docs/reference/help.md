<span class="ol-pill">UI reference</span>

# Help

<p class="lede">The floating Explain button, the guided tours and Send feedback.</p>

<figure markdown>
![Explain on the network canvas](../assets/ui/explain-anything-light.webp#only-light){ loading=lazy }
![Explain on the network canvas](../assets/ui/explain-anything-dark.webp#only-dark){ loading=lazy }
<figcaption>Explain on the network canvas</figcaption>
</figure>

## Explain anything

<div class="grid" markdown>

![explain-button](../assets/ui/explain-button-light.webp#only-light){ loading=lazy }
![explain-button](../assets/ui/explain-button-dark.webp#only-dark){ loading=lazy }

The floating info button on every Octoloom editor and panel (canvases, broker flow, chat, Governance, Welcome, New project). Turn it on, then click any card, panel, tool or canvas: instead of acting, the view tells you what that object is, when to use it and examples. Nothing is changed while it is on. Every card has a Docs link that opens the Octoloom documentation site (octoloom.a2d-ai.com) with a search for the object.

**When to use it:** Whenever you are unsure what something on screen does. Drag the button anywhere; every Octoloom tab follows, so it stays in the same place when you switch tabs.

</div>

**Examples and details:**

- Click the button (or press Enter on it), then click a broker card to read about brokers
- Hover first: the object that will be explained is outlined and named
- Esc, the close button or the info button again leaves Explain mode
- Drag the button out of the way; double-click it to put it back in its default place

## Send feedback

Report a bug, request a feature or share feedback without leaving VS Code. Pick the type card, write a subject and the description: Markdown, with a toolbar (bold, italic, code, lists, link, attach) and Write / Preview. Paste a screenshot into the description: it is attached and a Markdown reference (![name](attachment:name)) goes in at the cursor. Add optional sections with the + chips (for a bug: Steps to reproduce, What you expected) and remove them with ×, and pick up to 3 area chips if you like. Under Additional information to attach, tick Attach the Octoloom log (keys masked, shown before it is added) and Send my tooling versions (Octoloom, VS Code and OS); attach up to 5 screenshots or text files, and confirm that nothing you submit is confidential or sensitive. Submit sends it through A²D with your A²D connection, or with your Anypoint login when only Agent Fabric is connected: no GitHub account is needed, and A²D creates the issue in the private GitHub repository of the Octoloom team, labelled from-users (it is not public, so you get its number, not a link). Not connected (or A²D is down)? Open on GitHub opens the form in your browser, prefilled. Keys, tokens, JWTs, private keys and password values block the button until you remove them. The My feedback tab lists the issues you sent with this connection: open or closed, who is assigned, labels, and the replies the Octoloom team shares with you (filter All / Open / Closed, refresh).

**When to use it:** Something in Octoloom does not work, you miss a feature or want to tell us what works. Open it with Octoloom: Send Feedback, Home → Quick Actions → Send feedback, or the Send feedback status bar item (setting agentNetwork.feedback.showStatusBar). Tick "You may email me about this issue" if the team may contact you; your email never appears in the issue.

**Examples and details:**

- Bug: Setup & Connect says a prerequisite is missing although it is installed, with a screenshot and the Octoloom CLI log
- Feature: a new template for your use case
- Feedback: what worked well when you built your first network

<figure markdown>
![Send feedback](../assets/ui/feedback-filled-light.webp#only-light){ loading=lazy }
![Send feedback](../assets/ui/feedback-filled-dark.webp#only-dark){ loading=lazy }
<figcaption>Send feedback</figcaption>
</figure>
