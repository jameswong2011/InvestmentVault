---
date: 2026-12-09
tags: [research, cybersecurity, NET, governance]
sector: Cybersecurity
ticker: NET
source: 'https://laws.com/news/business/delaware-court-blocks-cloudflare-stock-restructuring-plan-11423420'
source_type: news
title: 'Delaware Court Blocks Cloudflare Stock Restructuring Plan'
propagated_to: [NET]
---

# Delaware Court Blocks Cloudflare Stock Restructuring Plan

## Thesis Delta

Consensus has treated the Class C / New Preferred recapitalisation as a one-court, one-appeal problem: the October 16 preliminary injunction (fiduciary duty, entire fairness) is before the Delaware Supreme Court, and the working assumption is that a reversal there lets the founders' control-plus-liquidity structure close. This 9 December ruling says that assumption is wrong. Vice Chancellor Laster granted summary judgment and a permanent injunction on a separate, contractual ground: the charter's Two-Thirds Provision applies, and the June 30 vote (~58–59% of voting power, founders 50.3%) did not reach it. So even a full win on the fiduciary appeal no longer clears the path; Cloudflare now needs either a second appellate reversal or a two-thirds vote, which in practice means winning roughly a third of non-founder voting power that showed only ~16–18% support in June. For [[Theses/NET - Cloudflare]] this moves Risk #9 (key person and control) and Management & Culture [MC-2] from "pending appeal" to "structurally blocked", and it keeps the founders on the existing Class B rules, under which selling erodes control. Conviction-trigger touches (flag only, for /sync): none. NET has no `## Conviction Triggers` section; the Outstanding Question on the Delaware Supreme Court ruling is narrowed, not answered.

## Summary

LAWS.com reported on 9 December 2026 that the Delaware Court of Chancery has blocked Cloudflare's plan to reorganise its stock and voting power. Cloudflare today runs a dual-class structure: the public owns Class A shares with one vote each, and the founders control Class B shares with ten votes each, which lets them control the company without owning a majority of the shares. The proposed "recapitalization" would have moved the company to a multi-class structure by creating non-voting Class C shares and a new "New Preferred" stock carrying nine votes per share. Founders would exchange their Class B shares for a mix of Class A and New Preferred, and could then sell Class C shares for cash without losing voting power. Under the current rules, selling Class B shares reduces their control. The board and a simple majority of voting power approved the plan, but it did not win a two-thirds supermajority.

Class A stockholder Mayank Kaul sued, arguing that the charter's "Two-Thirds Provision" requires approval from at least two-thirds of the voting power for any change inconsistent with the Class B rules in Article V. Laster agreed, granting summary judgment to the plaintiff and denying Cloudflare's request to hold that the provision did not apply. The mechanism of the ruling is substance over label. The new structure would remove the transfer restrictions and conversion requirements that govern Class B shares and replace them with different requirements built into the New Preferred, which the court read as changing the basic nature of the founders' control. The founders' votes were enough for a simple majority but not for two-thirds, so the plan cannot legally proceed.

The article frames the scope broadly. Delaware treats a certificate of incorporation as a contract between the company and its stockholders, so a supermajority requirement cannot be sidestepped with a simple majority. The ruling bears on any dual-class company trying to evolve into a multi-class structure, because courts will look at the actual effect on voting rights and control rather than at what the company calls the change. It also protects minority holders from having governance altered without the consent the IPO charter originally required, and stops founders from changing the rules of their own control to make selling easier while keeping power. On what comes next, the piece says Cloudflare may appeal, and notes a related companion case alleging the restructuring breached fiduciary duty, which is already on appeal. Counsel: Smith, Katzenstein & Jenkins, Purcell & Lefkowitz, and Bronstein, Gewirtz & Grossman for the plaintiff; Wilson Sonsini Goodrich & Rosati for Cloudflare.

Bloomberg Law's teaser on the same ruling adds that it is Laster's second order halting the reorganisation, after the October pause in the fiduciary-duty suit that is now before the Delaware Supreme Court.

## Evidence

| Item | Detail |
| --- | --- |
| Court / judge | Delaware Court of Chancery, Vice Chancellor J. Travis Laster [web: laws.com] |
| Case | Kaul v. Cloudflare, Inc., C.A. No. 2026-0810-JTL; submitted 12 Aug 2026, decided 9 Dec 2026 [web: courts.delaware.gov opinion excerpt] |
| Disposition | Plaintiff summary judgment granted, permanent injunction; Cloudflare cross-motion denied [web: laws.com; courts.delaware.gov opinion excerpt] |
| Current structure | Class A 1 vote/share (public); Class B 10 votes/share (founders) [web: laws.com] |
| Proposed structure | Non-voting Class C; New Preferred at 9 votes/share; Class B exchanged for Class A plus New Preferred [web: laws.com] |
| Vote required | Two-thirds of outstanding voting power for changes inconsistent with Article V [web: laws.com] |
| Vote obtained (30 Jun 2026 AGM) | ~58–59% of outstanding voting power, depending on the component [web: courts.delaware.gov opinion excerpt] |
| Founder voting power | 50.3% [web: courts.delaware.gov opinion excerpt; thesis MC-2] |
| Non-founder support | ~15.6–17.7% of the voting power of the remaining shares [web: courts.delaware.gov opinion excerpt] |
| Prior order | Preliminary injunction 16 Oct 2026 in the fiduciary-duty case; interlocutory appeal pending at the Delaware Supreme Court [web: bloomberglaw.com teaser; thesis] |

- Implied gap to clear: from ~58–59% to ≥66.7% of voting power, about 8 points, all from non-founder holders [est.].
- Cloudflare had committed to wait on implementation pending this case and the companion fiduciary case [web: courts.delaware.gov opinion excerpt].

## Contradiction Check

**[[Theses/NET - Cloudflare]] — Risk #9 (key person and control risk) and the Outstanding Question "Delaware Supreme Court ruling on the recapitalisation injunction".** The thesis frames the recap's fate as a single binary: an affirmance of the October 16 order leaves founder liquidity and control unresolved, a reversal "restores the control-without-economics arrangement stockholders approved in June". This ruling breaks that framing. It is a permanent injunction on charter-contract grounds, independent of the entire-fairness question, so a Supreme Court reversal of the October order no longer restores the arrangement on its own. The "approved in June" wording is also now legally wrong: the vote cleared a majority but not the threshold the charter requires. /sync should rewrite the Outstanding Question as two gates, the fiduciary appeal and this contractual ruling (plus any appeal of it), with a two-thirds re-vote as the only non-litigation route.

**Management & Culture [MC-2] (incentive duration / founder control) via [[Lens - Management and Culture]].** The thesis records the 50.3% vote "preserved via June 2026 Series FF recap". That line should read as blocked, not preserved. The practical effect cuts two ways for the book. Founder liquidity stays tied to the old Class B mechanics, so any continued Prince or Zatlyn selling (the thesis notes 0 open-market buys against 75 sells over five years) now erodes voting control, which aligns founders with public holders more than the recap would have. The other side is that a long governance overhang, with a possible re-vote campaign, a second appeal and eight stockholder complaints in the 10-Q, ties up management attention and legal cost. Neither affects the operating legs (Act IV revenue disclosure, NGR, SASE share), and the Act IV revenue-disclosure falsifier is untouched. Honest read: this is a governance ruling with low direct valuation impact, mildly positive for minority holders, and it challenges the thesis's procedural assumptions rather than its conviction (medium, unchanged).

Mental-model triggers (for /sync): charter-as-contract — a supermajority clause in the IPO charter is a hard constraint on founder-control engineering, and substance-over-label review means relabelling a recap does not avoid it.

## Source Excerpts

> "Through these changes, the Company will establish a new, multi-class structure inconsistent with the dual-class structure contemplated by Article V. The Two-Thirds Provision therefore applies to the Charter Amendments."

> "Under the new plan, the founders could sell Class C shares to make money without losing their voting power. This is different from the current rules, where selling Class B shares would reduce their control."

> "It shows that courts will look past the labels a company uses—such as calling a change a 'recapitalization'—and instead look at the actual effect of the change on voting rights and control."

Also reported by: https://www.law360.com/articles/2564853/cloudflare-founder-control-plan-permanently-blocked-in-del- (subscription) ; https://news.bloomberglaw.com/litigation/cloudflare-stock-overhaul-halted-again-over-voting-provision (subscription) ; https://www.law.com/delbizcourt/2026/12/10/cloudflare-cant-pass-recapitalization-charter-amendments-without-two-thirds-shareholder-vote/ (subscription) ; opinion text: https://courts.delaware.gov/opinions/download.aspx?id=404580 .
