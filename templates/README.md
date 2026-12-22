# Optional publication controls

The license is complete on its own. These examples help publishers give
notice and express access preferences on infrastructure they control.

## Project notice

Fill in [NO-CLAUDE-NOTICE](NO-CLAUDE-NOTICE) using the chosen license's
first three lines. Publish it beside the project notice. For a processor
or distributor handling a specific risk, obtain binding acceptance of
the relevant terms including onward processing and incident reporting.
Keep independent third-party notices and any required NOTICE file.

## Web publishing

- Merge the [robots.txt example](robots.txt) into the site's root
  `/robots.txt`. Replace `/covered/` with the paths served under X.
  Review existing specific and wildcard rules, alternate hosts and
  mirrors before deployment. A file in a project repository controls
  no other host. [Anthropic crawler guidance](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler)
- Hosted Claude browsers have separate identification. On a server you
  operate, apply your access policy to matching requests for covered paths
  using the published `Claude-Agent` signal and current provider guidance.
  User-agent strings alone cannot establish identity or model lineage.
  [Hosted browser guidance](https://support.claude.com/en/articles/18234133-how-do-anthropic-hosted-browsers-identify-themselves-when-they-browse-the-web-on-a-user-s-behalf)
- **The [TDMRep example](tdmrep.json) reserves mining rights by path for
  all readers of that response.** The protocol has no provider selector.
  Publishing it globally at `/.well-known/tdmrep.json` would signal a
  broader reservation than the X exclusion. For a targeted policy, use
  the specific notice and crawler rules above. Where available, serve
  `TDM-Reservation: 1` only on covered resource responses for identified
  excluded clients. Keep those responses out of shared caches. Check the
  resulting headers for excluded and ordinary visitors. The JSON example
  illustrates the path-level format for hosts independently choosing a
  broader reservation. [TDM Reservation Protocol](https://www.w3.org/community/reports/tdmrep/CG-FINAL-tdmrep-20240510/)

Review platform grants before uploading. Public hosting can involve
separate permissions for the host and users, including in-service forks.
[GitHub Terms, section D](https://docs.github.com/en/site-policy/github-terms/github-terms-of-service#d-user-generated-content)

## Private incident report

Use a private channel. Record the first credible indication and its time
zone, affected version or digest, processing route, relevant settings,
steps taken, affected recipients and response times. Separate confirmed
facts from unresolved leads. Keep identifiers proportionate, redact
unrelated data and avoid sending the underlying work through an excluded
service. For each affected branch, document contact, evidence of containment,
deletion or isolation, remaining risk, and the next review date. Sections
12–17 of the selected license supply the deadline and survival rules.
