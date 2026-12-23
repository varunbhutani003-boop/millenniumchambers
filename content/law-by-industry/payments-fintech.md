# Payments and Fintech in India: the law founders run into

## Law by Industry, Payments and fintech, updated 24 December 2026

A payments company in India handles other people's money, so almost everything it does needs permission from the Reserve Bank of India (RBI) or sits under a direction issued by it. The founder's risks are a returned licence application, a penalty for weak merchant checks, a frozen settlement account, a business model that depends on a fee the law does not yet allow, and criminal exposure for payments routed to a banned activity. This page sets out those problems, the text of the law behind each, and what the industry and other countries are doing about them.

**In short:** No one may run a payment system without RBI authorisation under section 4 of the Payment and Settlement Systems Act, 2007, and most of what goes wrong afterwards traces back to the RBI Master Direction on payment aggregators, the rule on charges in section 10A of the same Act, and police powers over bank accounts.

### Where founders get stuck

1. Authorisation. RBI's status list as on 16 December 2026 shows 102 online payment aggregator applications and 17 cross-border applications as returned, withdrawn or refused. An existing aggregator whose application is returned is told to stop the activity and close its nodal or escrow accounts within 180 days.

2. Merchant checks. The aggregator answers for the merchants it onboards. RBI penalties in this sector are usually for know-your-customer lapses. In March 2026 RBI imposed a penalty of Rs 3.10 lakh on a prepaid instrument issuer for issuing full-KYC instruments without completing KYC of the holders.

3. Frozen accounts. A cyber-fraud complaint against one customer of one merchant can lead to a hold on a merchant's or an intermediary's whole account. High Courts dealt with this repeatedly in 2026.

4. Revenue. From January 2020 the law barred any charge on UPI and RuPay debit card payments. Parliament changed that in August 2026, a fee on some merchant payments above Rs 2,000 was announced in September 2026, and its start has been deferred.

5. Payments for banned activity. Since 1 May 2026 it is an offence to facilitate a payment towards an online money gaming service. Gaming was a large source of volume for several payment companies.

6. Data. Payment data must be stored only in India, and the main duties under the Digital Personal Data Protection Act, 2023 begin on 13 May 2027.

### The law behind each problem

**Authorisation.** Section 4(1) of the Payment and Settlement Systems Act, 2007 (PSS Act) opens:

> 4. Payment system not to operate without authorisation. - (1) No person, other than the Reserve Bank, shall commence or operate a payment system except under and in accordance with an authorisation issued by the Reserve Bank under the provisions of this Act:

Section 26(1) of the PSS Act gives the consequence:

> (1) Where a person contravenes the provisions of section 4 or fails to comply with the terms and conditions subject to which the authorisation has been issued under section 7, he shall be punishable with imprisonment for a term which shall not be less than one month but which may extend to ten years or with fine which may extend to one crore rupees or with both and with a further fine which may extend to one lakh rupees for every day, after the first during which the contravention or failure to comply continues.

Both are quoted from RBI's published copy of the Act. For payment aggregators the detail is in the Reserve Bank of India (Regulation of Payment Aggregators) Directions, 2025, issued on 15 September 2025 and updated on RBI's site as on 11 November 2026. Paragraphs 5(b), 5(e) and 6(a) read:

> b. A non-bank entity shall seek authorisation for operating as a PA by submitting an application through RBI's online portal. An entity, regulated by any of the financial sector regulator(s), shall apply along with a 'No Objection Certificate' (NOC) from such regulator(s), within 45 days of obtaining the NOC.

> e. Application of an entity, not meeting the minimum capital requirement, or which is incomplete / not in the prescribed form, shall be returned.

> a. An entity seeking authorisation to commence or carry on PA business shall have a minimum net-worth of ₹15 crore at the time of tendering application for authorisation; and shall attain a minimum net-worth of ₹25 crore by the end of third financial year of grant of authorisation.

The Direction covers online, physical point-of-sale and cross-border aggregators. A company that only supplies technology and never handles funds is a payment gateway and is outside it. A new entrant cannot start until authorisation is granted.

**Merchant checks.** Paragraph 13 of the same Direction says:

> a. A PA shall undertake customer due diligence (CDD) of its merchants in accordance with MD on KYC. While onboarding, the PA shall, with the merchant's consent, retrieve the merchant's KYC record from CKYCR. The process defined in MD on KYC should be followed in case CKYCR record is found to be not updated.

> h. The PA must also monitor transactions subsequently undertaken by the merchants to ensure that these transactions are in line with latter's business profile and ensure adherence to other aspects of MD on KYC while conducting its operations.

> i. Non-bank PA shall register itself with the Financial Intelligence Unit-India (FIU-IND) in compliance with MD on KYC and meet the reporting requirements listed therein.

RBI's enforcement framework of 30 January 2025 describes the penalty power in section 30 of the PSS Act:

> 2. In terms of section 30 of the PSS Act, Reserve Bank is empowered to impose a penalty not exceeding ₹10 lakh or twice the amount involved in such contravention or default where such amount is quantifiable, whichever is more, in case of contraventions / defaults of the nature mentioned in sub-sections (2), (3) and (6) of section 26 of the PSS Act. Where such contravention or default is a continuing one, a further penalty up to ₹25,000/- for every day after the first during which the contravention or default continues, can also be imposed.

The duty does not end at onboarding. Paragraph 13(j) gave one year from 15 September 2025 to bring older merchants up to the new standard. Reports in September 2026 said RBI extended this to 15 March 2027. The current date should be read from the Direction on RBI's site.

**Frozen accounts.** Police act under section 106 of the Bharatiya Nagarik Suraksha Sanhita, 2023, which replaced section 102 of the Code of Criminal Procedure. Sub-sections (1) and (3) read:

> 106. (1) Any police officer may seize any property which may be alleged or suspected to have been stolen, or which may be found under circumstances which create suspicion of the commission of any offence.

> (3) Every police officer acting under sub-section (1) shall forthwith report the seizure to the Magistrate having jurisdiction and where the property seized is such that it cannot be conveniently transported to the Court, or where there is difficulty in securing proper accommodation for the custody of such property, or where the continued retention of the property in police custody may not be considered necessary for the purpose of investigation, he may give custody thereof to any person on his executing a bond undertaking to produce the property before the Court as and when required and to give effect to the further orders of the Court as to the disposal of the same:

The section does not say how much of an account may be held or for how long. The Ministry of Home Affairs issued a standard operating procedure on 2 January 2026 for complaints on the national cybercrime portal, and the courts have filled the rest. On 21 May 2026 the Delhi High Court, in Kailash Chand Sondhi v. National Cyber Crime Co-ordination Centre, held that there cannot be a blanket or disproportionate freezing of bank accounts and limited the hold to the disputed Rs 20,000. The Allahabad High Court (Ritesh Yadav v. Reserve Bank of India, reported August 2026) and the Rajasthan High Court (Balaji Enterprises v. RBI, reported August 2026) took the same line: a lien on the disputed amount is the ordinary course. See also [cyber fraud complaints and bank refunds](/cyber-fraud-complaint-1930-bank-refund).

**Charges on UPI and RuPay.** Section 10A of the PSS Act, in RBI's copy as amended up to 2019, read:

> 10-A. Bank, etc., not to impose charge for using electronic modes of payment. - Notwithstanding anything contained in this Act, no bank or system provider shall impose, whether directly or indirectly, any charge upon a person making or receiving a payment by using the electronic modes of payment prescribed under section 269-SU of the Income Tax Act, 1961 (43 of 1961).

Section 2 of the Taxation and Other Laws (Amendment) Act, 2026 (Act 21 of 2026, assented to on 17 August 2026) changed it:

> 2. In the Payment and Settlement Systems Act, 2007, in section 10A, for the words, figures and letters "the electronic modes of payment prescribed under section 269SU of the Income-tax Act, 1961", the words "one or more electronic modes of payment as the Central Government may, by notification, specify" shall be substituted with effect from the date of publication of this Act in the Official Gazette.

The bar now covers only the modes the Central Government notifies. By notification S.O. 5067(E) dated 14 September 2026 the Department of Financial Services kept it for RuPay debit cards and for UPI payments up to Rs 2,000. The text of that notification should be read in the Gazette. The National Payments Corporation of India then announced a merchant discount rate of 0.4 per cent on specified person-to-merchant UPI payments above Rs 2,000, capped at Rs 300, from 15 October 2026. The start was deferred until after Diwali, and no new date had been reported as of 1 December 2026. A petition challenging the fee is before the Supreme Court, which issued notice on 28 September 2026 and declined an interim stay.

**Payments towards online money gaming.** Section 7 of the Promotion and Regulation of Online Gaming Act, 2025, in force from 1 May 2026, reads:

> 7. No bank, financial institution, or any other person facilitating financial transactions or authorisation of funds shall engage in, permit, aid, abet, induce or otherwise facilitate any transaction or authorisation of funds towards payment for any online money gaming service.

Section 9(3) of that Act gives the punishment:

> (3) Any person who engages in any transaction or authorisation of funds in contravention of section 7 shall be punished with imprisonment for a term which may extend to three years or with fine which may extend to one crore rupees or with both.

The words "any other person facilitating financial transactions" reach aggregators, wallets and their programme managers. A merchant that hides gaming behind another business category puts its payment provider at risk, which is why transaction monitoring under paragraph 13(h) matters.

**Data.** RBI's circular on Storage of Payment System Data dated 6 April 2018 says:

> All system providers shall ensure that the entire data relating to payment systems operated by them are stored in a system only in India. This data should include the full end-to-end transaction details / information collected / carried / processed as part of the message / payment instruction. For the foreign leg of the transaction, if any, the data can also be stored in the foreign country, if required.

Paragraph 9(c) of the aggregator Direction applies this to payment aggregators, and RBI's framework lists inadequate storage of payment data in India among the contraventions it penalises. The Digital Personal Data Protection Act, 2023 adds notice, consent and breach reporting duties from 13 May 2027. Those are covered in [DPDP Act compliance for startups](/dpdp-act-compliance-startups-india) and [the 72-hour breach rule](/data-breach-72-hours-dpdp-act).

### What a business in this industry must have in place

1. An RBI authorisation under section 7 of the PSS Act for each aggregator category it runs, held by a company incorporated in India whose memorandum covers the activity.
2. Net worth of Rs 15 crore at application and Rs 25 crore by the end of the third financial year after authorisation, certified by the statutory auditor.
3. Escrow accounts for merchant funds as required by Chapter V of the Direction, kept apart from the company's own money.
4. Registration with FIU-IND, merchant due diligence under RBI's KYC Directions, and continuing transaction monitoring.
5. A board-approved information security policy and an annual system and cyber security audit by a CERT-In empanelled auditor (paragraph 9), with payment data stored only in India.
6. A dispute resolution mechanism with refund timelines, and a named officer with an escalation matrix shown on the website (paragraph 8).
7. For cross-border business, separate handling of inward and outward funds, dealings in foreign currency only through an Authorised Dealer, and a limit of Rs 25 lakh per transaction (paragraph 11).
8. RBI's prior approval before a takeover or change of control, which applies even while an application is pending (paragraph 7(c)).
9. Written merchant agreements covering refunds, failed transactions, chargebacks and prohibited businesses.
10. A DPDP plan for notices, consent records, processor contracts and breach reporting before 13 May 2027.

Prepaid instrument issuers and lenders have separate RBI directions. The [NBFC and fintech page](/nbfc-fintech-lawyer-gurgaon) covers the lending side.

### What other countries are doing

European Union. The European Parliament adopted the third Payment Services Directive and the Payment Services Regulation on 15 December 2026. Publication in the Official Journal is expected in early 2027, with the main rules applying 21 months after entry into force. They put more fraud liability on payment providers and extend payee name checks to all credit transfers. An Indian company serving European merchants through a licensed partner should expect that partner to pass these duties down by contract.

United States. The Office of the Comptroller of the Currency issued its final rule under the GENIUS Act on 21 October 2026, effective 18 January 2027. Payment stablecoin issuers must hold segregated reserves at least equal to what they have issued and may not pay yield for holding the coin. Indian exporters and remittance businesses will meet dollar stablecoin settlement offers from US counterparties, and FEMA still governs what an Indian resident may accept.

United Kingdom. New safeguarding rules for payment and e-money firms (Financial Conduct Authority policy statement PS25/12) took effect on 7 May 2026, tightening how customer funds are protected and audited. Indian firms that hold a UK licence or bank through a UK e-money institution are affected directly.

### What founders are worried about now

1. When the UPI merchant fee will start. It was deferred from 15 October 2026 and no date had been announced by 1 December 2026.
2. The 30 per cent cap on any one app's share of UPI volume. The deadline is 31 December 2026 after two extensions, and as of mid-December no decision on a further extension had been reported. The two largest apps together handled about 77 per cent of volume in October 2026.
3. Re-verification of existing merchants. Aggregators told RBI in September 2026 that they expected to finish about 80 per cent by the original date, citing in-person checks on small merchants.
4. Account freezes and liens arising from cybercrime complaints, which continued to reach the High Courts through 2026.
5. New security obligations. RBI issued Master Directions on Cyber Resilience and Digital Payment Security Controls for non-bank payment system operators on 5 November 2026, and aggregators must follow them.

### What the industry is asking for

1. The Payments Council of India wrote to the Prime Minister in March 2025 asking for zero MDR to be reconsidered, with 0.3 per cent on UPI for large merchants only and an MDR on RuPay debit cards. On 7 August 2026 it said UPI would stay free for consumers and small merchants.
2. The Standing Committee on Finance, in its 44th report tabled in the Lok Sabha on 12 August 2026, asked the government to notify the tiered MDR framework quickly, keeping small merchants and person-to-person transfers exempt.
3. Retailer bodies took the other side. The All India Mobile Retailers Association asked for a fixed nominal charge instead of 0.4 per cent, and the All India Consumer Products Distributors Federation estimated Rs 7,000 to 9,000 crore in added annual cost. They met the Finance Minister on 30 September 2026.
4. The Payments Council of India was reported on 28 May 2026 to be preparing a safe harbour framework for submission to RBI, under which a licensed entity that follows the prescribed compliance steps would be protected from liability for a merchant's wrongdoing.
5. Payment aggregators asked RBI in September 2026 for more time to complete merchant re-verification.

### Where the law could do more

1. Section 106 of the Sanhita was written for movable property found in suspicious circumstances. Bank balances need their own rule on how much may be held and for how long. The principle that the courts have settled, a lien on the disputed sum only, could be written into the statute or the rules so that a merchant does not need a writ petition to get it.
2. A returned application ends an existing business in 180 days. Paragraph 5(e) of the Direction says only that an incomplete or under-capitalised application shall be returned. A short reasoned order and a window to cure defects would help applicants and would cost the regulator little.
3. Section 7 of the Online Gaming Act carries imprisonment for a payment provider without saying what level of knowledge is required. A statement that a regulated entity which has done the prescribed due diligence and monitoring is not liable for a merchant's concealment would align it with paragraph 13 of RBI's Direction.
4. The fee on UPI now rests on a Gazette notification and an announcement by the network operator. Merchants and providers plan a year ahead, so a notified start date with a fixed notice period would reduce disputes of the kind now in court.
5. Payment data is subject to RBI's storage rule and, from May 2027, to the DPDP Act. A single statement from RBI and the Data Protection Board on retention periods and breach reporting would spare companies two sets of answers to the same question.

### Sources

- [Payment and Settlement Systems Act, 2007 (RBI's published text, as amended up to 2019)](https://rbi.org.in/Scripts/PublicationsView.aspx?id=21042)
- [RBI, Master Direction on Regulation of Payment Aggregator, 15 September 2025, updated as on 11 November 2026](https://rbi.org.in/Scripts/BS_ViewMasDirections.aspx?Id=12896)
- [RBI, Status of applications received under the PSS Act, as on 16 December 2026](https://www.rbi.org.in/Scripts/bs_viewcontent.aspx?Id=4236)
- [RBI, Framework for imposing monetary penalty and compounding of offences under the PSS Act, 30 January 2025](https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12773&Mode=0)
- [RBI press release on a penalty under sections 30(1) and 26(6) of the PSS Act, 27 March 2026](https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=62452)
- [RBI circular, Storage of Payment System Data, 6 April 2018](https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11244&Mode=0)
- [Taxation and Other Laws (Amendment) Act, 2026 (Act 21 of 2026), text as passed and assented](https://www.caalley.com/itax26/TAXATION824202654015PM.pdf)
- [Bharatiya Nagarik Suraksha Sanhita, 2023 (Gazette text, PRS Legislative Research)](https://prsindia.org/files/bills_acts/bills_parliament/2023/The%20Bharatiya%20Nagarik%20Suraksha%20Sanhita,%202023.pdf)
- [Promotion and Regulation of Online Gaming Act, 2025 (India Code)](https://www.indiacode.nic.in/bitstream/123456789/22148/1/a2025-32.pdf)
- [Press Information Bureau, Online Gaming Rules, 2026, 22 April 2026](https://pib.gov.in/PressReleasePage.aspx?PRID=2254606)
- [Delhi High Court, Kailash Chand Sondhi v. National Cyber Crime Co-ordination Centre, W.P.(C) 4597/2026, 21 May 2026](https://delhihighcourt.nic.in/app/showFileJudgment/59621052026CW45972026_201026.pdf)
- [All India Radio News, NPCI postpones MDR on select UPI transactions, 15 October 2026](https://newsonair.gov.in/npci-postpones-implementation-of-mdr-on-select-person-to-merchant-upi-transactions/)
- [LiveLaw, notification S.O. 5067(E) on UPI and RuPay charges, 15 September 2026](https://www.livelaw.in/top-stories/centre-prohibits-charges-on-upi-transactions-up-to-rs-2000-rupay-debit-card-550015)
- [Moneylife, Supreme Court declines interim stay on UPI MDR, 28 September 2026](https://www.moneylife.in/article/upi-mdr-charges-above-2000-supreme-court-declines-interim-stay-seeks-govts-explanation/81778.html)
- [Inc42, UPI volumes for November 2026 and status of MDR and the market share cap, 1 December 2026](https://inc42.com/?p=582846)
- [Gizbot, UPI 30 per cent cap deadline, 11 December 2026](https://www.gizbot.com/news/upi-30-percent-market-share-cap-deadline-phonepe-google-pay-npci-130293.html)
- [Outlook Business, Standing Committee on Finance 44th report on tiered MDR, 12 August 2026](https://www.outlookbusiness.com/economy-and-policy/panel-warns-delay-in-tiered-mdr-rollout-may-hit-payment-firms-cybersecurity-spend)
- [Inc42, retailer bodies on the UPI MDR rollout, 8 October 2026](https://inc42.com/?p=575088)
- [ThePrint, Payments Council of India letter on zero MDR, 24 March 2025](https://theprint.in/economy/pci-submits-letter-to-pm-modi-seeking-re-evaluation-of-zero-mdr-for-upi-and-rupay-debit/2563325)
- [Business Standard, fintechs seek safe harbour framework, 28 May 2026](https://www.business-standard.com/finance/news/fintechs-seek-safe-harbour-framework-126052801424_1.html)
- [Business Today, payment aggregators seek more time for merchant re-KYC, 4 September 2026](https://www.businesstoday.in/latest/corporate/story/payment-aggregators-seek-more-time-from-rbi-to-complete-merchant-re-kyc-report-553334-2026-09-04)
- [LiveLaw, Allahabad High Court on lien limited to the disputed amount, 14 August 2026](https://www.livelaw.in/high-court/allahabad-high-court/cyber-fraud-allahabad-hc-bank-lien-disputed-amount-mha-sop-545790)
- [Bar and Bench, Rajasthan High Court on freezing of bank accounts, 22 August 2026](https://www.barandbench.com/news/litigation/rajasthan-high-court-lays-down-rules-to-prevent-indiscriminate-freezing-of-bank-accounts)
- [Stibbe, European Parliament adopts PSD3 and the PSR, 15 December 2026](https://www.stibbe.com/publications-and-insights/what-changes-now-that-the-european-parliament-has-adopted-psd3-and-the)
- [Covington, OCC final rule implementing the GENIUS Act, October 2026](https://www.cov.com/en/news-and-insights/insights/2026/10/occ-finalizes-rule-to-implement-the-genius-act-and-issues-application-and-reporting-guidance-key-takeaways)
- [Osborne Clarke, new UK payments safeguarding rules take effect, May 2026](https://www.osborneclarke.com/insights/new-uk-payments-safeguarding-rules-take-effect-further-fca-review-come)

This page is general information and not legal advice.

[All industries](/law-by-industry)
