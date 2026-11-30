<h1 align="center"><b>Credit report: GT (Goodyear Tire & Rubber Co)</b></h1>

<p align="center"><i>From <code>TEMPLATE.md</code>. Updated 2026-11-30. USD mm. Status: partial (first pass; filings through the Q3'26 10-Q and 4 Nov 2026 release). Filings in <code>financial_statements/companies/gt/filings/</code>.</i></p>

**Verdict (first pass):** a levered cyclical with deteriorating cash flow, a thin equity cushion, but a bond covenant package that is light and not (yet) being used to leak value. The CDS move (280bp at YE25 to 902bp) is driven by falling earnings, a \$1.2bn nine-month cash burn and a new "transformation" process, not by anything in the documents. Near-term maturity is \$818mm in March 2027, pre-funded by the June 2026 notes. CDS is XR14 (no restructuring trigger).

## Market snapshot
<p align="center"><img src="charts/GT_cds_equity_1y.png" width="720"></p>

- 5Y CDS 902bp on 19 Nov 2026 vs 495bp at 30 Sep and 280bp at YE25. Equity \$3.61 vs \$4.97 and \$8.76.<sup>1</sup>
- Two legs: 16-20 Oct (553 to 645bp) and 9-19 Nov (680 to 902bp, 797 on 12 Nov alone +61bp). Cause of neither identified in the filings. The Q3 release day (4 Nov) was quiet: CDS -17bp, equity up.<sup>1,2</sup> The 21 Sep +47bp is the IMM roll, not news.
- CDS is about 296bp wider than the 1y equity regression implies (902 vs 606): credit is pricing worse than equity.<sup>1</sup>

Sources: 1) Markit CDS (Databricks) and equity prices via the cache of `claude_repos/timeseries_slideshow_tool`, through 19 Nov 2026; chart made by `credit_reports/make_chart.py` · 2) [Q3'26 earnings release, 4 Nov 2026](../financial_statements/companies/gt/filings/earnings/gt_2026-11-04_8-K_q32026nrearningsrelease_dr.htm) ([SEC](https://www.sec.gov/Archives/edgar/data/42582/000162828026070193/q32026nrearningsrelease_dr.htm))

## CDS reference & deliverables
- CDS: GT, HY index. Markit `GT` (SNRFOR, USD, **XR14**, 500bp). RED `3BA7A5` / pair `3BA7A5AI5`. BBG `GT CDS USD SR 5Y D14 Corp`.<sup>1</sup>
- Reference entity: The Goodyear Tire & Rubber Company (Ohio), the public parent itself. CIK 0000042582, NASDAQ: GT. No ultimate parent.<sup>1,2</sup>
- Deliverable: all of the parent's senior unsecured notes (below), plus any qualifying loan claims. Mappings bond proxy: 5.25% 2031 (ISIN US382550BR12, \$600mm).<sup>1,3</sup>
  - Guaranteed notes: 4.875% Mar 2027 \$700mm, 5% 2029 \$850mm, 6.625% 2030 \$500mm, 5.25% Apr 2031 \$550mm, 5.25% Jul 2031 \$600mm, 8.875% 2032 \$1,050mm, 5.625% 2033 \$450mm.<sup>3</sup>
  - Issued by GT but not guaranteed (older / Cooper legacy): 7.625% Mar 2027 \$118mm, 7% Mar 2028 \$150mm. Same ranking as the guaranteed notes.<sup>4</sup>
  - Issued by GEBV, guaranteed by GT and the US/Canadian guarantors: 2.75% EUR notes Aug 2028 (EUR 400mm, \$455mm). Deliverable only through GT's guarantee (inferred; check the CDS terms on affiliate guarantees).<sup>4</sup>
- Not deliverable (other entities' debt, no GT guarantee found): European RCF and AR securitization at GEBV, Chinese and other foreign bank debt. Inferred.
- XR14: restructuring is NOT a credit event, so an out-of-court amend-and-extend would not trigger the CDS.

Sources: 1) [CDS mappings file](../../cds_mappings/cds_mappings_final.csv) · 2) [10-K FY2025, cover](../financial_statements/companies/gt/filings/annual/gt_2025-12-31_10-K_gt-20251231.htm) ([SEC](https://www.sec.gov/Archives/edgar/data/42582/000162828026006708/gt-20251231.htm)) · 3) [10-Q Q3'26, Item 2, Outstanding Notes / Supplemental Guarantor Information](../financial_statements/companies/gt/filings/quarterly/gt_2026-09-30_10-Q_gt-20260930.htm) ([SEC](https://www.sec.gov/Archives/edgar/data/42582/000162828026070703/gt-20260930.htm)) · 4) [10-Q Q3'26, Note 8](../financial_statements/companies/gt/filings/quarterly/gt_2026-09-30_10-Q_gt-20260930.htm) ([SEC](https://www.sec.gov/Archives/edgar/data/42582/000162828026070703/gt-20260930.htm))

## Corporate structure
Shape: one public parent that is both the issuer and the main US operating company, with US/Canadian guarantor subsidiaries below it and a separate, self-financed European group (GEBV) beside them. Exhibit 21 is a flat list, so the ownership chain between entities is not in the filings (open).<sup>1</sup>

```
The Goodyear Tire & Rubber Company (GT, Ohio, NASDAQ)        <- CDS reference entity, issues the notes,
 |                                                              borrows under the US first-lien RCF
 |-- US / Canadian guarantor subsidiaries (16 at FY24)       <- guarantee the notes and the US RCF
 |     15 US (incl. Cooper Tire & Rubber Co LLC and its holdcos, Goodyear Export,
 |     Wingfoot Brands, Goodyear International) + Goodyear Canada Inc.
 |
 |-- Goodyear Europe B.V. (GEBV, Netherlands)                <- Europe holding / finance entity
 |     |  with Goodyear Germany GmbH and Goodyear Operations S.A. (Luxembourg)
 |     |  borrow under the EUR 800mm European RCF; GEBV issued the 2.75% EUR notes
 |     |  (guaranteed by GT and the US/Canada guarantors); its subsidiaries sell receivables
 |     |  into the EUR 300mm securitization
 |     +-- operating subsidiaries in Germany, France, UK, Luxembourg, Poland (Debica), Italy, Spain ...
 |
 +-- Rest of world (Asia Pacific, Latin America, Africa, Middle East): about 100 more subsidiaries,
       with China, South Africa, Serbia and Argentina subject to cash-transfer restrictions
```

- **GEBV = Goodyear Europe B.V.** (the report's shorthand, not the company's). Its debt sits outside the US guarantor group, so it is structurally ahead of the parent's notes on European assets.<sup>2</sup>
- **Guarantors:** 16 entities as of FY24 (15 US plus Goodyear Canada), "generally holding or operating companies". Foreign subsidiaries do not guarantee the notes. The FY25 list was not downloaded (open).<sup>3</sup>
- **Size:** Exhibit 21 lists about 20 US and over 100 foreign subsidiaries. Twelve are not wholly owned, for example Goodyear India 74%, Goodyear Malaysia 51%, Goodyear Thailand 66.9%, Goodyear Indonesia 85%, Debica (Poland) 87.25%; minority equity is \$160mm.<sup>1,4</sup>
- **Cooper Tire** (bought 2021) sits under US guarantor holdcos; its 7.625% 2027 notes are GT-issued and not guaranteed.<sup>3,5</sup>
- **Disposals:** the off-the-road tire business went to Yokohama Rubber (a peer) in February 2025, with Dunlop and polymer chemicals following in 2025. Entities in the FY24 list marked as sold: Goodyear Earthmover (Australia) and Nippon Giant Tire.<sup>1,5</sup>
- **Not consolidated:** C.A. Goodyear de Venezuela and Wingfoot Corporation are majority-owned but outside the consolidation.<sup>1</sup>

Sources: 1) [10-K FY2024, Exhibit 21](../financial_statements/companies/gt/filings/annual/gt_2024-12-31_10-K_gt-ex21_1.htm) ([SEC](https://www.sec.gov/Archives/edgar/data/42582/000095017025020763/gt-ex21_1.htm)) · 2) [10-Q Q3'26, Note 8](../financial_statements/companies/gt/filings/quarterly/gt_2026-09-30_10-Q_gt-20260930.htm) ([SEC](https://www.sec.gov/Archives/edgar/data/42582/000162828026070703/gt-20260930.htm)), European revolving credit facility · 3) [10-K FY2024, Exhibit 22](../financial_statements/companies/gt/filings/annual/gt_2024-12-31_10-K_gt-ex22_1.htm) ([SEC](https://www.sec.gov/Archives/edgar/data/42582/000095017025020763/gt-ex22_1.htm)) · 4) 10-Q Q3'26, balance sheet (minority equity) · 5) [10-K FY2025, Item 1 and Note 16](../financial_statements/companies/gt/filings/annual/gt_2025-12-31_10-K_gt-20251231.htm) ([SEC](https://www.sec.gov/Archives/edgar/data/42582/000162828026006708/gt-20251231.htm)). The diagram is my summary of these; the placement of GEBV and the operating subsidiaries below it is inferred.

## 1. Character & Control
1. **Control** (done): plain. Widely held, one class, one vote per share, no controller.<sup>1</sup>
   - BlackRock 11.5%, Vanguard 10.2%, Wellington 8.8%, Dimensional 5.8%. Index and asset managers, no activist or strategic holder listed. Insider ownership is small (not totalled).<sup>1</sup>
   - Independent chair (Koellner), 12 of 14 directors independent, annual elections, no poison pill.<sup>1</sup>
   - Chain: GT (parent, issuer) > US/Canadian guarantor subsidiaries and foreign operating subsidiaries (GEBV in Europe). Ex. 21 is a long list (Cooper Tire entities among them); wholly-owned status not checked.<sup>2</sup>
2. **Financial policy** (done): not aggressive.
   - No dividend and no buyback programme, none planned.<sup>3</sup> No leverage target found in the 10-K or proxy (open: earnings call).
   - Policy is de-levering by asset sales (\$2.2bn proceeds in 2025), but net debt has since risen again (see Capacity).<sup>4</sup>
3. **Strategic intent** (done): RESTRUCTURE / SHRINK, with a possible larger change coming.
   - "Goodyear Forward" (portfolio sales, \$1.5bn run-rate cost saves) was declared complete in 2025. OTR, the Dunlop brand and polymer chemicals were sold.<sup>4</sup> 2026: closing Fayetteville (1,750 jobs, \$535-565mm charges), two chemical plants, EMEA restructuring.<sup>3</sup>
   - New on 4 Nov: a dedicated transformation office to pursue "broader operational and strategic opportunities", and an interim CFO.<sup>5</sup> Read: possible further disposals or a separation. Watch for any move of value away from the guarantor group (see Covenants 1).
   - Legacy: the sold OTR and chemicals businesses still trade with GT under supply and offtake agreements, so the sales did not fully separate them.<sup>4</sup>
4. **Track record** (partial): mixed.
   - Cooper Tire acquisition (2021) added debt and the 7.625% 2027 notes. Debt was then cut through 2025 disposals.<sup>4</sup>
   - No uptier or drop-down in the documents read. IRS dispute over a 2021 intercompany IP sale was settled with the IRS on 29 Jul 2026, with no material cash effect.<sup>3</sup>
   - Guidance credibility: Q4'25 segment income "well ahead of expectations", then 9M26 segment income fell 52%.<sup>6</sup> Open: formal FY26 guidance (not in the filings).

Sources: 1) [2026 proxy, beneficial ownership and Board](../financial_statements/companies/gt/filings/annual/gt_2026-04-13_DEF%2014A_a2026goodyearproxystatement.htm) ([SEC](https://www.sec.gov/Archives/edgar/data/42582/000162828026015463/a2026goodyearproxystatement.htm)) · 2) [10-K FY2024, Exhibit 21](../financial_statements/companies/gt/filings/annual/gt_2024-12-31_10-K_gt-ex21_1.htm) ([SEC](https://www.sec.gov/Archives/edgar/data/42582/000095017025020763/gt-ex21_1.htm)) · 3) [10-Q Q3'26, MD&A and Notes 3, 12](../financial_statements/companies/gt/filings/quarterly/gt_2026-09-30_10-Q_gt-20260930.htm) ([SEC](https://www.sec.gov/Archives/edgar/data/42582/000162828026070703/gt-20260930.htm)) · 4) [10-K FY2025, Item 1](../financial_statements/companies/gt/filings/annual/gt_2025-12-31_10-K_gt-20251231.htm) ([SEC](https://www.sec.gov/Archives/edgar/data/42582/000162828026006708/gt-20251231.htm)) · 5) [Q3'26 earnings release](../financial_statements/companies/gt/filings/earnings/gt_2026-11-04_8-K_q32026nrearningsrelease_dr.htm) ([SEC](https://www.sec.gov/Archives/edgar/data/42582/000162828026070193/q32026nrearningsrelease_dr.htm)) · 6) [Q4'25 earnings release](../financial_statements/companies/gt/filings/earnings/gt_2026-02-09_8-K_d32741dex991.htm) ([SEC](https://www.sec.gov/Archives/edgar/data/42582/000119312526042892/d32741dex991.htm)); 10-Q Q3'26, MD&A

## 2. Capacity
1. **Leverage** (done): rose from about 2.6x to about 3.9x net in nine months; the company reports no EBITDA, so this is my own proxy.
   - Proxy EBITDA = segment operating income + reported D&A (flatters: D&A includes accelerated depreciation, and rationalization cash costs are outside segment income).<sup>1</sup>

   | | FY23 | FY24 | FY25 | LTM Q3'26 |
   |---|---|---|---|---|
   | Segment operating income | 943 | 1,302 | 1,057 | 721 |
   | Proxy EBITDA | n/a | 2,351 | 2,102 | 1,684 |
   | Total debt incl. leases and overdrafts | n/a | 7,782 | 6,198 | 7,369 |
   | Cash | 902 | 810 | 801 | 812 |
   | Net debt / proxy EBITDA | n/a | 3.0x | 2.6x | 3.9x |
   | Interest expense | 532 | 522 | 445 | about 415 |
   | Proxy EBITDA / interest | n/a | 4.5x | 4.7x | 4.1x |

   - Not the same as the EV / EBITDA of 5.3x in Competition: that is Bloomberg's EV (\$8.7bn, includes equity and probably leases and minorities) over Bloomberg's EBITDA (\$1.64bn). Net leverage here uses net debt only (\$6,557mm) over my proxy EBITDA (\$1,684mm).

2. **Cash flow** (done): FCF is negative in most years and 2026 is worse than 2025 before the Q4 seasonal inflow.<sup>1</sup>
   - FCF (CFO less capex): FY23 -18, FY24 -490, FY25 -30. 9M26 -1,245 (9M25 -1,365). FY25 Q4 inflow was about +1,335, helped by \$376mm of deferred divestiture cash. No such help in Q4'26.<sup>1,2</sup>
   - 9M26: working capital absorbed \$871mm, capex \$481mm (down \$168mm), rationalization cash \$161mm. Net loss \$691mm.<sup>2</sup>
   - Q4'26 guide: volumes down slightly, raw materials -\$170mm YoY, unabsorbed overhead -\$45mm, inflation -\$110mm, vs Goodyear Forward savings +\$110mm. Net negative.<sup>2</sup>
3. **Liquidity and the maturity wall** (done): ample on paper, with one date to watch.
   - Cash \$812mm plus \$3,639mm undrawn, but the first-lien RCF borrowing base is \$270mm below its \$2.75bn size and availability of \$2,422mm is borrowing-base limited. EUR RCF undrawn only \$290mm (drawn \$619mm, up from nil).<sup>2</sup>
   - Maturities: \$818mm of 2027 notes due 15 Mar 2027 (about 3.5 months out), \$1,035mm in 2027 in total, \$802mm 2028, \$864mm 2029. The \$1,050mm 8.875% 2032 notes (June 2026) were issued to repay the 2027s and temporarily sit in the revolvers.<sup>2,3</sup> Funding gap risk if the revolvers are not repaid and re-drawn in time. Inferred.
   - Off-balance sheet: \$844mm of receivables factored, \$589mm of supplier finance in payables. Both can shrink in stress.<sup>2</sup>

Sources: 1) [10-K FY2025, financial statements and Note 16](../financial_statements/companies/gt/filings/annual/gt_2025-12-31_10-K_gt-20251231.htm) ([SEC](https://www.sec.gov/Archives/edgar/data/42582/000162828026006708/gt-20251231.htm)); proxy EBITDA is my own calculation · 2) [10-Q Q3'26, MD&A, cash flow, Note 8](../financial_statements/companies/gt/filings/quarterly/gt_2026-09-30_10-Q_gt-20260930.htm) ([SEC](https://www.sec.gov/Archives/edgar/data/42582/000162828026070703/gt-20260930.htm)) · 3) 10-K FY2025, maturities table (Note 16) and Outstanding Notes

## 3. Capital
1. **Book equity** (done): Goodyear shareholders' equity \$2,634mm (\$3,233mm at YE25), against \$7,369mm of debt. Tangible equity about \$1,950mm after \$44mm goodwill and \$640mm intangibles.<sup>1</sup>
2. **Market cushion** (done): market cap about \$1.0bn (288mm shares at \$3.61, 19 Nov). EV about \$7.8bn, so net debt is about 85% of EV. Thin: a further 15-20% fall in EV impairs the unsecured notes. Inferred.<sup>1,2</sup>
3. **Junior capital** (done): none beneath the notes except common equity. No preferred or subordinated debt. Net retained earnings fell \$691mm in 9M26.<sup>1</sup>

Sources: 1) [10-Q Q3'26, balance sheet](../financial_statements/companies/gt/filings/quarterly/gt_2026-09-30_10-Q_gt-20260930.htm) ([SEC](https://www.sec.gov/Archives/edgar/data/42582/000162828026070703/gt-20260930.htm)) · 2) Market data per Market snapshot; EV is my own calculation

## 4. Collateral
1. **What secures what** (done): the notes are unsecured. The banks are secured.<sup>1</sup>
   - US first-lien RCF (\$2.75bn, due May 2030): first lien on US and Canadian receivables and inventory, certain US plants, equity of US subsidiaries and 65% of most direct foreign subsidiaries, and substantially all other assets.<sup>1,2</sup> The unsecured notes are "effectively subordinated" to it.
   - European RCF (EUR 800mm, due Jan 2028): secured at GEBV and its guarantors (German assets for the German tranche), with unsecured guarantees from the parent and US/Canadian guarantors.<sup>1</sup>
2. **Structural position** (done): the guarantors are the US and Canadian subsidiaries only. Non-guarantors (Europe, Asia, Latin America) carry their own debt first: EUR RCF \$619mm, AR securitization \$228mm, Chinese facilities \$156mm, other foreign \$316mm, EUR notes \$455mm.<sup>3</sup>
   - Guarantor group: 9M26 sales \$6,433mm of \$12,671mm (51%); FY25 57%. Guarantors are owed \$1,537mm by non-guarantors, so the guarantor claim on foreign value is largely intercompany.<sup>3</sup>
3. **Asset value** (partial): PP&E \$7.5bn book, inventory \$3.7bn, receivables \$3.1bn. Closure charges show plants realise little: Fayetteville non-cash charges \$290-310mm. Disposal prices: \$2.2bn gross for OTR, Dunlop and chemicals in 2025.<sup>3,4</sup> No appraisal found.
4. **CDS deliverability** (done): the reference entity is the issuer of the notes, so all the parent's notes deliver. Cheapest-to-deliver will be the shortest or lowest-priced unsecured note once the 2027s mature. Nothing to deliver from a parent or sister company.

Sources: 1) [10-K FY2025, Note 16](../financial_statements/companies/gt/filings/annual/gt_2025-12-31_10-K_gt-20251231.htm) ([SEC](https://www.sec.gov/Archives/edgar/data/42582/000162828026006708/gt-20251231.htm)) · 2) [First lien credit agreement, 19 May 2025 (A&R), Section 5.08 and Collateral definition](../financial_statements/companies/gt/filings/gt_2025-08-08_10-Q_EX-10.1_livecopygt-20250630xexx101.htm) ([SEC](https://www.sec.gov/Archives/edgar/data/42582/000162828025039165/livecopygt-20250630xexx101.htm)) · 3) [10-Q Q3'26, Note 3, Note 8, Supplemental Guarantor Information](../financial_statements/companies/gt/filings/quarterly/gt_2026-09-30_10-Q_gt-20260930.htm) ([SEC](https://www.sec.gov/Archives/edgar/data/42582/000162828026070703/gt-20260930.htm)) · 4) 10-K FY2025, Item 1

## 5. Covenants
1. **LEAKAGE** (done): the bond indentures have almost no restricted-payment or debt limits. The bank agreement does, and that is the binding constraint.<sup>1,2</sup>
   - Notes (8.875% 2032 indenture): only liens, sale-leaseback and merger covenants plus future guarantors. No restricted payments, no debt incurrence test, no asset-sale covenant, no unrestricted subsidiary concept.<sup>1</sup> So the notes themselves would not stop a dividend, a drop-down or an asset sale.
   - US RCF: restricted payments need no default, a 2.0x EBITDA / interest incurrence test, and capacity in a builder basket (50% of consolidated net income from the Reference Date, plus equity proceeds), with an extra general basket of \$800mm.<sup>2</sup> Net losses currently shrink the builder (100% of deficits deducted), so dividends are effectively blocked. Open: compute the basket.
   - Unrestricted subsidiaries: the Board may designate any subsidiary unrestricted if the investment fits within restricted-payment capacity (or the subsidiary has assets of \$1,000 or less).<sup>2</sup> Drop-down risk is real in the new transformation process. Open: check whether the notes guarantee release terms follow the RCF.
   - 2025 and 2026 disposals (OTR, Dunlop, chemicals) were arm's-length sales for cash, not leakage.<sup>3</sup>
2. **Debt and lien limits** (done): RCF allows U.S. bank debt up to the greater of \$3.5bn or a borrowing-base formula (60% of inventory, 80% of receivables), up to \$3.0bn of it first-lien, plus EUR 800mm European bank debt, plus ratio debt at 2.0x.<sup>2</sup> Indenture liens: secured debt over principal property is free up to \$3.5bn of U.S. bank debt, then limited to 12.5% of consolidated net tangible assets (sale-leaseback).<sup>1</sup> About \$1.5-2bn of secured room under the notes. Inferred.
3. **Triggers** (done):
   - Change of control put at 101%, but only on a change of control PLUS a ratings downgrade (double trigger).<sup>1</sup>
   - Notes: cross-acceleration (not cross-default) at \$150mm; \$150mm unpaid judgment. RCF: cross-default at \$100mm of Material Indebtedness.<sup>1,2</sup>
   - Springing maintenance: US RCF needs EBITDA / interest at least 2.0x only if available cash plus availability falls below \$275mm (now \$2,476mm). EUR RCF and the securitization require GEBV net debt / EBITDA of at most 3.0x every quarter; compliant, level not disclosed. Open: GEBV headroom is the nearest tripwire.<sup>3</sup>
4. **Who is bound** (done): notes bind the parent and the US/Canadian guarantors; RCF covenants bind the parent and restricted subsidiaries; GEBV has its own leverage covenant.<sup>1,2,3</sup>

Sources: 1) [8.875% 2032 notes, Thirteenth Supplemental Indenture, 4 Jun 2026, Sections 4.03-4.07, 6.01 and Permitted Liens](../financial_statements/companies/gt/filings/gt_2026-06-04_8-K_EX-4.2_d113133dex42.htm) ([SEC](https://www.sec.gov/Archives/edgar/data/42582/000119312526256547/d113133dex42.htm)) · 2) [First lien credit agreement, 19 May 2025, Sections 6.01, 6.02, 6.06 and Unrestricted Subsidiary definition](../financial_statements/companies/gt/filings/gt_2025-08-08_10-Q_EX-10.1_livecopygt-20250630xexx101.htm) ([SEC](https://www.sec.gov/Archives/edgar/data/42582/000162828025039165/livecopygt-20250630xexx101.htm)) · 3) [10-Q Q3'26, Covenant Compliance](../financial_statements/companies/gt/filings/quarterly/gt_2026-09-30_10-Q_gt-20260930.htm) ([SEC](https://www.sec.gov/Archives/edgar/data/42582/000162828026070703/gt-20260930.htm)) · The older notes' indentures (2017, 2021) not read: assumed similar per 10-K

## 6. Classes
1. **Map** (done), most senior first:
   - Secured: US first-lien RCF (\$57mm drawn of \$2.75bn); EUR RCF at GEBV (\$619mm); AR securitization (\$228mm); foreign bank debt at subsidiaries (about \$470mm).
   - Senior unsecured, guaranteed by US/Canada: \$4.7bn of notes (list under CDS reference).
   - Senior unsecured, GT-issued but not guaranteed: 7.625% 2027 \$118mm, 7% 2028 \$150mm. GEBV's EUR notes (\$455mm) are unsecured at GEBV with a GT and US/Canada guarantee.
   - Behind all of these on cash: pensions, OPEB, asbestos, trade (below).<sup>1</sup>
2. **Intercreditor and voting** (partial): RCF lenders hold the collateral under a collateral agent; notes holders vote under a trustee indenture (majority consent). The reaffirmation agreement of May 2025 confirms the guarantee and security structure. Open: no intercreditor with a second class of secured debt was found.<sup>2</sup>
3. **Non-debt claims** (done):
   - Pensions and OPEB: US plans overfunded +\$77mm; non-US -\$215mm; OPEB -\$231mm; net about -\$369mm at YE25 (not alarming).<sup>3</sup>
   - Product liability / asbestos: \$435mm total reserves; asbestos \$112mm gross, about 50% insured, 28,500 pending claims, \$11mm paid in 9M26. Could rise materially (stated).<sup>1</sup>
   - Trade \$3.8bn (incl. \$589mm supplier finance); operating leases \$1.0bn; rationalization accruals \$193mm.<sup>1</sup>
4. **Path in distress** (inferred): negotiated, and likely out of court. Secured RCF lenders sit ahead of the notes, so any deal needs them. The bank / EUR facilities and 2027 notes are the pressure points. With XR14, an amend-and-extend would not trigger the CDS, so a credit event needs a missed payment or filing, which is less likely than a quiet restructuring.

Sources: 1) [10-Q Q3'26, Notes 3, 8, 12](../financial_statements/companies/gt/filings/quarterly/gt_2026-09-30_10-Q_gt-20260930.htm) ([SEC](https://www.sec.gov/Archives/edgar/data/42582/000162828026070703/gt-20260930.htm)) · 2) [Reaffirmation Agreement, 19 May 2025](../financial_statements/companies/gt/filings/gt_2025-08-08_10-Q_EX-10.2_livecopygt-20250630xexx102.htm) ([SEC](https://www.sec.gov/Archives/edgar/data/42582/000162828025039165/livecopygt-20250630xexx102.htm)) · 3) [10-K FY2025, Note 18](../financial_statements/companies/gt/filings/annual/gt_2025-12-31_10-K_gt-20251231.htm) ([SEC](https://www.sec.gov/Archives/edgar/data/42582/000162828026006708/gt-20251231.htm))

## 7. Competition
1. **Industry structure** (done): concentrated at the top, competitive below. Two global leaders, Bridgestone and Michelin, then Continental, Hankook, Pirelli and Asian imports. Pricing is "highly competitive".<sup>1</sup>
2. **Position** (done): weaker cost position. The 10-K says its footprint "is less cost-competitive than that of our principal competitors" and capex / sales is below peers. Brand strength is in the Goodyear name; share and pricing power not quantified (open).<sup>1</sup>
   - Positive: price/mix improving (+\$153mm in Q3), higher-value 18" and above tires 44% of volume, OE share gains.<sup>2</sup>
   - **Valuation vs peers** (Bloomberg, 30 Nov 2026): GT trades in line on trailing EBITDA but at a premium on forward, because the market expects its EBITDA to fall about 23% in FY26 while peers are flat.<sup>3</sup>

   | | EV (\$bn) | LTM EBITDA (\$bn) | EV / LTM | FY26E EBITDA (\$bn) | EV / FY26E |
   |---|---|---|---|---|---|
   | **Goodyear** | 8.7 | 1.64 | **5.3x** | 1.26 | **6.9x** |
   | Michelin | 28.6 | 5.00 | 5.7x | 5.08 | 5.6x |
   | Bridgestone | 36.2 | 5.70 | 6.4x | 5.58 | 6.5x |
   | Continental | 22.9 | 2.79 | 8.2x | 3.02 | 7.6x |
   | Hankook Tire & Technology | 9.6 | 2.51 | 3.8x | 2.67 | 3.6x |
   | Pirelli | 10.5 | 1.78 | 5.9x | 1.71 | 6.1x |
   | Yokohama Rubber | 10.9 | 1.89 | 5.8x | 1.76 | 6.2x |
   | Sumitomo Rubber | 5.2 | 1.12 | 4.6x | 0.99 | 5.2x |
   | Toyo Tire | 3.5 | 0.79 | 4.4x | 0.79 | 4.4x |
   | Kumho Tire | 2.2 | 0.64 | 3.5x | 0.68 | 3.2x |
   | Peer median (9) | | | 5.7x | | 5.6x |

   - Caveats: Continental includes ContiTech (not a pure tyre maker). Enterprise value and EBITDA are Bloomberg's own definitions and currency-converted, so they are not like-for-like with my GT proxy (EBITDA 1.68bn, EV about 7.8bn); Bloomberg's GT EV is higher (likely leases and minorities, inferred). FY26E is consensus for the current fiscal year.
3. **Threats** (partial): import pressure in Americas, tariffs (+\$52mm cost in 9M26), EV and new technologies. Customer concentration: OE is 19% of sales; no single customer named. Replacement is about 81% of units and sold through dealers.<sup>1</sup>

Sources: 1) [10-K FY2025, Item 1 and Item 1A](../financial_statements/companies/gt/filings/annual/gt_2025-12-31_10-K_gt-20251231.htm) ([SEC](https://www.sec.gov/Archives/edgar/data/42582/000162828026006708/gt-20251231.htm)) · 2) [Q3'26 earnings release](../financial_statements/companies/gt/filings/earnings/gt_2026-11-04_8-K_q32026nrearningsrelease_dr.htm) ([SEC](https://www.sec.gov/Archives/edgar/data/42582/000162828026070193/q32026nrearningsrelease_dr.htm)); 10-Q Q3'26, MD&A · 3) Bloomberg BQL (`curr_entp_val`, `ebitda` LTM and FY1 consensus, USD), pulled 30 Nov 2026 via `data_pipeline/shared/bbg_bql.py`

## 8. Contracts
Low: discretionary replacement demand, no take-or-pay.
1. **Contracted share**: OE (19% of sales) is programme-based with automakers, short-dated and volume-linked; the rest is replacement sales through dealers and retailers (about 750 own stores). No backlog.<sup>1</sup>
2. **Counterparties and pass-through**: price increases lag raw materials (Q4'26 raw materials -\$170mm). Labour is contracted: USW master agreement to April 2029 (cost visibility, no flexibility).<sup>1,2</sup>
3. **Not contracted**: almost everything. Supply and offtake agreements with the buyers of OTR and Dunlop are small.<sup>1</sup>

Sources: 1) [10-K FY2025, Item 1](../financial_statements/companies/gt/filings/annual/gt_2025-12-31_10-K_gt-20251231.htm) ([SEC](https://www.sec.gov/Archives/edgar/data/42582/000162828026006708/gt-20251231.htm)) · 2) [10-Q Q3'26, MD&A overview](../financial_statements/companies/gt/filings/quarterly/gt_2026-09-30_10-Q_gt-20260930.htm) ([SEC](https://www.sec.gov/Archives/edgar/data/42582/000162828026070703/gt-20260930.htm))

## 9. Correlation
1. **Cyclicality** (done): high operating leverage. Segment income 1,302 (FY24) to 1,057 (FY25) to 721 LTM on sales down only 5%: lower production and fixed-cost absorption cost \$458mm in 9M26 alone.<sup>1</sup> Automotive production and replacement demand are cyclical. Downturn history (2020) not in the filings read.
2. **Wrong-way risk** (inferred): moderate to high. Tyre plants are specialised and a stressed seller faces lower volumes and raw-material swings together, so asset values would fall in the scenario where GT fails. Plant closures are already being written down heavily.
3. **Recovery implication** (inferred): below the standard 40%. The notes are unsecured behind a secured US facility (\$2.75bn plus up to \$3.5bn secured room), foreign subsidiary debt, and pension / asbestos claims, and guarantor value is mostly US/Canadian. A rough range is 25-35%; a first guess, not a model. Open: build a waterfall using the borrowing base and guarantor assets.

Sources: 1) [10-Q Q3'26, MD&A](../financial_statements/companies/gt/filings/quarterly/gt_2026-09-30_10-Q_gt-20260930.htm) ([SEC](https://www.sec.gov/Archives/edgar/data/42582/000162828026070703/gt-20260930.htm)); [10-K FY2025, segment note](../financial_statements/companies/gt/filings/annual/gt_2025-12-31_10-K_gt-20251231.htm) ([SEC](https://www.sec.gov/Archives/edgar/data/42582/000162828026006708/gt-20251231.htm))

## Open items / next documents to read
- Why CDS jumped on 16-20 Oct and 9-19 Nov (news search, 8-Ks, the Q3 call transcript for the transformation office and any leverage target).
- FY26 guidance and the transformation office scope: earnings call 5 Nov (not downloaded).
- Reasons for the CFO change (interim CFO since the Q2 release): check 8-Ks.
- FY25 Exhibit 21 / 22 (not downloaded; FY24 used). Re-run `download_annual_reports.py 42582 gt`.
- GEBV net debt / EBITDA headroom against the 3.0x test: needs GEBV figures, not in the group filings.
- Builder-basket calculation under US RCF Section 6.02 from the Reference Date.
- Indentures of the older notes (2017, 2021 April, 7.625% Cooper, EUR notes) and the guarantee-release clause; whether GT's guarantee of the GEBV EUR notes is a qualifying guarantee for the CDS.
- Recovery waterfall (collateral value vs secured claims), and 2027 refinancing plan for the March 2027 maturity.
- Ratings history and any rating actions (not in filings).
