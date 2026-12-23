# Jordan Posada — Email Development Portfolio

Three original demonstration emails for a fictional wellness subscription brand. These are practice/portfolio samples, not campaigns deployed at AG1, Thrive Market, Mailchimp or Nutrafol. No employer assets or customer data are used.

## Files
- index.html: self-contained portfolio viewer, with desktop/mobile preview and downloadable source.
- welcome.html: onboarding email.
- renewal.html: static renewal preview using invented customer information.
- renewal-klaviyo.html: corresponding Klaviyo template with personalization and fallbacks.
- promotion.html: promotional email with responsive two-column layout.

## Technical notes
- Presentation tables, inline CSS, max-width wrapper, Outlook conditional table, responsive breakpoint, live text, hidden preheader, and labeled CTA links.
- Dark-mode overrides are progressive enhancement; email client support varies.
- Klaviyo template assumes custom profile properties named `Next Delivery Date` (display-ready string) and `Subscription Product` (string). Configure and validate them in the sending account. Missing properties display fallback text.
- All URLs are placeholders on example.com. Replace links, sender address, footer and compliance content before sending. The dynamic version uses Klaviyo's unsubscribe link tag; verify all template syntax in Klaviyo preview.

## QA status
Source structure checked locally. Browser previews are illustrative; no live send, Litmus, Outlook, Gmail, Apple Mail or Klaviyo validation has been performed. Before using these samples as evidence of your work, review and customize the code yourself and be prepared to explain it.

## Publish a shareable link
1. Create a public GitHub repository (for example `email-portfolio`).
2. Upload all files in this folder to the repository root.
3. Under Settings > Pages, choose Deploy from a branch, main, / (root), and save.
4. Once GitHub publishes the site, copy the actual URL shown in Pages and use it in the job application.
