# Contributing to HOMESERVER Documentation

Welcome to the HOMESERVER documentation project! We're thrilled you're interested in helping make our documentation better. Whether you're fixing a typo, clarifying instructions, or adding entirely new guides, your contributions help users worldwide understand and get the most from their HOMESERVER platform.

`main` is the default branch. People read the owner manual through MkDocs, and local assistants use [`docs/llms.txt`](docs/llms.txt) to find the Markdown guides. When you add, move, rename, or remove a page, keep the navigation in [`mkdocs.yml`](mkdocs.yml) and the titles, paths, and order in `docs/llms.txt` in sync.

## Why Documentation Matters

Great documentation is the bridge between powerful technology and empowered users. Every improvement you make helps someone:
- Set up their HOMESERVER successfully
- Troubleshoot an issue independently
- Discover a feature they didn't know existed
- Feel confident managing their digital sovereignty

## How Easy Is It to Contribute?

**Very easy!** If you can edit a text file, you can contribute to this documentation.

- **No complex setup**: Just edit Markdown files
- **Contributor agreement required**: You must sign a Contributor License Agreement (CLA). Contributions are licensed under the **Business Source License 1.1**, which converts to **AGPL v3.0** three years after each version's release. See [license](license).
- **Quick turnaround**: Documentation improvements are typically reviewed within days
- **All skill levels welcome**: From fixing typos to writing comprehensive guides

## Ways to Contribute

### Quick Fixes (5-10 minutes)

- **Fix typos and grammar**: Spotted a misspelling? Fix it!
- **Update outdated information**: Version numbers, URLs, deprecated features
- **Clarify confusing sections**: If something was unclear to you, improve it for others
- **Add missing links**: Connect related documentation pages

### Medium Contributions (30-60 minutes)

- **Expand existing guides**: Add missing steps, screenshots, or troubleshooting tips
- **Improve organization**: Restructure sections for better flow
- **Add examples**: Real-world scenarios help users understand concepts
- **Create "Common Pitfalls" sections**: Help users avoid mistakes

### Major Contributions (2+ hours)

- **Write new guides**: Document features, services, or workflows
- **Create tutorial series**: Step-by-step learning paths for new users
- **Add troubleshooting sections**: Comprehensive problem-solving guides
- **Translate content**: Help non-English speakers (future feature)

## Getting Started

### Edit and Preview Locally

1. **Clone the repository**:
   ```bash
   git clone --branch main https://github.com/HOMESERVERSLTD/documentation.git
   cd documentation
   ```

2. **Install MkDocs** (for local preview):
   ```bash
   pip install mkdocs mkdocs-material
   ```

3. **Start the preview server**:
   ```bash
   mkdocs serve
   ```
   Visit http://localhost:8000 to see your changes live

4. **Make your edits** in the `docs/` directory and check them in the local preview.

## Documentation Structure

### Directory Layout

```
docs/
├── index.md                    # Home page
├── setup/                      # Setup guides
│   ├── setup-physical.md      # Hardware setup
│   ├── setup-network.md       # Network configuration
│   ├── setup-admin.md         # Admin access
│   ├── setup-security.md      # Security setup
│   ├── setup-verification.md  # Verification steps
│   └── setup-management.md    # Ongoing management
├── services/                   # Service documentation
│   ├── jellyfin.md
│   ├── vaultwarden.md
│   └── ...
├── developers/                 # Developer docs
├── certificates/               # Certificate management
├── admin/                     # System administration
└── troubleshooting/           # Problem solving
```

### Adding a New Page

1. **Create your Markdown file** in the appropriate `docs/` subdirectory
2. **Write your content** (see Writing Guidelines below)
3. **Add to navigation** by editing `mkdocs.yml`:
   ```yaml
   nav:
     - Section Name:
       - Page Title: path/to/your-file.md
   ```

### Writing Guidelines

#### Content Quality

- **Accuracy first**: Verify all technical information
- **User-centric**: Write for the person trying to accomplish something
- **Clear and concise**: Simple language, short paragraphs
- **Actionable**: Focus on what users can do
- **Complete**: Include prerequisites, steps, and verification

#### Formatting Standards

**Headings:**
```markdown
# Page Title (H1 - one per page)
## Major Section (H2)
### Subsection (H3)
#### Details (H4)
```

**Code blocks:**
```markdown
```bash
command --with-arguments
```
```

**Links:**
```markdown
[Link text](../other-page.md)  # Relative links to other docs
[External](https://example.com)  # External links
```

**Notes and warnings:**
```markdown
!!! note
    This is important information.

!!! warning
    This could cause problems if ignored.

!!! tip
    Here's a helpful suggestion.
```

**Images:**
- Place images in appropriate subdirectories
- Use descriptive filenames: `jellyfin-dashboard-overview.png`
- Include alt text: `![Jellyfin dashboard](images/jellyfin-dashboard.png)`

#### Voice and Tone

- **Direct address**: Use "you" and "your" (not "the user")
- **Active voice**: "Click the button" not "The button should be clicked"
- **Encouraging**: "You can now..." not "The system allows..."
- **Honest about complexity**: Don't oversimplify if something is genuinely complex
- **Respectful**: Assume users are intelligent but may lack specific knowledge

#### Examples

**Good:**
```markdown
## Accessing Jellyfin

1. Open your web browser
2. Navigate to `https://homeserver.local:8096`
3. Log in with the credentials you created during setup
4. You'll see the Jellyfin dashboard

If you see a certificate warning, this is normal for self-signed certificates.
Click "Advanced" and proceed to the site.
```

**Not as good:**
```markdown
## Jellyfin Access

The user must use a web browser to access Jellyfin at the URL. Authentication
is required. Certificate warnings may appear.
```

## Testing Your Documentation

Before submitting, verify:

- [ ] **Accuracy**: All commands, URLs, and instructions are correct
- [ ] **Completeness**: No missing steps that would confuse users
- [ ] **Links work**: Test all links to other pages
- [ ] **Code blocks**: Verify commands are copy-pasteable and work
- [ ] **Formatting**: Preview looks good, no broken Markdown
- [ ] **Spelling**: Run a spell checker

## Commit Message Guidelines

Keep it simple and descriptive:

**Good examples:**
- `Fix typo in Jellyfin setup instructions`
- `Add troubleshooting section for Vaultwarden connection issues`
- `Update certificate renewal guide with new process`
- `Expand setup-physical.md with network diagram`

**Less helpful:**
- `Update docs`
- `Fix stuff`
- `Changes`

If you're making multiple changes, list them:
```
Improve Jellyfin documentation

- Add section on hardware transcoding
- Fix incorrect port number
- Add screenshot of dashboard
- Clarify library setup steps
```

## Submitting Changes

1. **Contact [HOMESERVER LLC](mailto:owner@arpaservers.com)** to arrange the required contributor agreement and ask where to send your changes.
2. **Give your submission a clear title** and describe what you changed, why, and what you checked.
3. **Respond to feedback** from the maintainers.

### Submission Template

Feel free to use this template:

```markdown
## What I Changed
Brief summary of your changes.

## Why
Why are these changes needed? What problem do they solve?

## Testing
- [ ] Previewed locally with mkdocs serve
- [ ] Verified all links work
- [ ] Checked spelling and grammar
- [ ] Tested any commands or procedures
```

### Review Process

Maintainers check your changes for accuracy and working links, and make sure the navigation and assistant index list the same pages in the same order. They may ask for revisions before accepting a contribution.

### Response Time

We aim to review documentation submissions within **3 days**. Simple fixes (typos, broken links) are often accepted within 24 hours.

## Documentation Philosophy

Our documentation follows these principles:

### 1. User-First Always

Every page should answer:
- What is this?
- Why do I care?
- How do I use it?
- What if it doesn't work?

### 2. Assume Intelligence, Not Knowledge

Users are smart but may not know HOMESERVER-specific details. Don't oversimplify, but do explain.

### 3. Show, Don't Just Tell

Examples, screenshots, and step-by-step instructions beat abstract descriptions.

### 4. Keep It Current

Outdated documentation is worse than no documentation. Update as the platform evolves.

### 5. Progressive Disclosure

Start with the essentials, then provide details for those who need them.

## Topics We Need Help With

Looking for ideas? These areas could use attention:

### High Priority
- Troubleshooting guides for common setup issues
- More screenshots and visual guides
- Service-specific optimization tips
- Real-world usage examples

### Medium Priority
- Advanced administration guides
- Performance tuning documentation
- Integration guides for third-party tools
- FAQ sections for each service

### Nice to Have
- Video tutorial scripts (we can record them)
- Comparison guides (HOMESERVER vs. other solutions)
- Use case documentation (home media server, small business, etc.)
- Best practices guides

## Getting Help

### Questions About Contributing?

- **Check existing docs**: Browse the repository for examples
- **Ask a question**: Contact the maintainers if you're unsure what to change
- **Share a draft**: Ask for feedback early

### Questions About Content?

- **Test it yourself**: Set up HOMESERVER and verify the process
- **Ask maintainers**: We're happy to help you get details right
- **Flag uncertainty**: If you're not sure about something, mention it in your submission

## Recognition

Documentation contributors are valued members of the HOMESERVER community:

- **Listed in contributors**: Your name in the project contributors list
- **Mentioned in updates**: Significant contributions noted in release announcements
- **Building expertise**: You're helping define best practices
- **Helping thousands**: Your work benefits every HOMESERVER user

## Common Questions

**Q: I found an error but I'm not sure how to fix it. Should I still report it?**  
A: Yes. Tell the maintainers which page is wrong and describe what you found.

**Q: English isn't my first language. Can I still contribute?**  
A: Yes! We'll help with any language polish needed. Your technical knowledge and user perspective are valuable.

**Q: Can I copy documentation from other projects?**  
A: Only if it's clearly licensed for reuse (like CC-BY or public domain). Always attribute sources.

**Q: I disagree with how something is explained. Should I change it?**  
A: Discuss it with the maintainers first. Explain what was unclear and how you would improve it.

**Q: How technical should documentation be?**  
A: Match the audience. Setup guides should be accessible, developer docs can be more technical.

## License

Documentation contributions are licensed under this repository's **Business Source License 1.1**. Each version converts to the **GNU Affero General Public License v3.0 (AGPL v3.0)** three years after its release. See [license](license) for the full terms.

All contributors must sign a Contributor License Agreement (CLA) that grants HOMESERVER LLC certain rights to their contributions while maintaining their copyright.

---

**Thank you for helping make HOMESERVER documentation better for everyone!**

Every improvement you make helps someone accomplish their goals and take control of their digital life. That's powerful.

*HOMESERVER LLC - Professional Digital Sovereignty Solutions*


## Profiles and their folders

This repo is the whole manual. Each kind of box serves its own profile of it.

- `mkdocs.yml` is the whole manual: every page and the full sidebar. Build it to check your work.
- `mkdocs.homeserver.yml`, `mkdocs.homesi.yml` and `mkdocs.hometv.yml` are the three profiles. Each one inherits `mkdocs.yml` and states its own title, its own sidebar and the folders it leaves out. A box serves the file for its own profile.
- `docs/homeserver/`, `docs/homesi/` and `docs/hometv/` each hold the pages for one kind of box. A box does not show the other two folders.
- Every page outside those three folders is shared. Put a page there only if it is true on every box.
- A page that is true on two kinds of box is written once in each of the two folders, in the words of that box.
- A shared page does not link to a page inside a profile folder.

When you add, move or remove a page:

1. Change the sidebar in `mkdocs.yml`.
2. Change `docs/llms.txt` to match it line for line.
3. Change the sidebar of each profile that shows the page.
4. Build all four files: `mkdocs build -f <file>`.

No password, key or token value goes on a page, in any branch.

## The four parts

Every profile shows the same four parts in the bar at the top.

- **Start here**: set up the box. The first pages a person reads.
- **Use your box**: one page for each thing the box does.
- **How it works**: the rules that are the same on every box. These pages are in `docs/how/` and are shared.
- **Look up**: the word list, and older pages that are not yet checked.

Each profile's front page is `docs/<profile>/index.md`. The small file `docs/assets/front-<profile>.js` opens it when a reader lands on the root of the manual. The shared `docs/index.md` is what a reader without scripts sees, and what the assistant reads.

A page that is not yet checked against the box says so in a warning at its top.
