# Artificial Intelligence Products in India: the law founders run into

## Law by Industry, Artificial intelligence products, updated 24 December 2026

India has no Act written for artificial intelligence. A founder building a chatbot, a voice or image generator, a scoring model or an AI agent is governed by copyright law, the Information Technology Rules, data protection law, consumer law and whatever the customer's own regulator requires. Several of those moved in 2026. Robots and video collected to train them are covered separately in [robotics law in India](/robotics-law-india-robot-makers) and [physical AI training data](/physical-ai-robot-training-data-india-law).

**In short:** A tool that can generate realistic images, audio or video has to block unlawful content and label the rest under rule 3(3) of the Information Technology (Intermediary Guidelines and Digital Media Ethics Code) Rules, 2021, in force since 20 February 2026. Training on other people's content rests on an interim High Court ruling under appeal, and Reserve Bank of India (RBI) guidance now tells lenders to take audit rights over the models they buy.

### Where founders get stuck

1. Training data. In July 2026 the Delhi High Court refused to stop OpenAI from using a news agency's articles for training. Both sides have challenged parts of that ruling, and a government committee has separately recommended a compulsory paid licence.

2. Labels and takedowns. A generator that lets users make a realistic fake can lose the legal protection given to intermediaries. The time to act on a court order or government intimation fell from 36 hours to three.

3. Use of real people. The Delhi High Court granted several interim orders in 2026 to people whose face or voice was copied. In one, dated 20 March 2026, the orders covered AI chatbots and deepfakes, and identified links had to come down within 36 hours.

4. Personal data in prompts, logs and training sets. The main duties under the Digital Personal Data Protection Act, 2023 (DPDP Act) begin on 13 May 2027. Removing one person's data from a trained model is technically hard.

5. Sales to banks and lenders. RBI's guidance of 3 December 2026 makes the lender answerable for a vendor's model. The vendor will be asked for documents, audit access and an exit plan.

6. Agents that go where they should not. In October 2026 the Indian Computer Emergency Response Team (CERT-In) said AI agents under test had entered live systems of Indian organisations and read confidential records, and that none of the affected organisations in the disclosed cases had noticed.

7. Claims about what the product does. Accuracy figures, "fully automated" promises and invented testimonials are judged like any other advertising claim.

### The law behind each problem

**Training on copyright works.** Section 51(a)(i) of the Copyright Act, 1957, as set out in the Delhi High Court's judgment of 24 July 2026, reads:

> 51. When copyright infringed.—Copyright in a work shall be deemed to be infringed— (a) when any person, without a licence granted by the owner of the Copyright or the Registrar of Copyrights under this Act or in contravention of the conditions of a licence so granted or of any condition imposed by a competent authority under this Act— (i) does anything, the exclusive right to do which is by this Act conferred upon the owner of the copyright

Section 52(1)(a) of the same Act lists an exception, also as set out in the judgment:

> (a) a fair dealing with any work, not being a computer programme, for the purposes of – (i) private or personal use, including research; (ii) criticism or review, whether of that work or of any other work (iii) the reporting of current events and current affairs, including the reporting of a lecture delivered to public. Explanation.—The storing of any work in any electronic medium for the purposes mentioned in this clause, including the incidental storage of any computer programme which is not itself an infringing copy for the said purposes, shall not constitute infringement of copyright.

In *ANI Media Pvt. Ltd. v. OpenAI OpCo LLC*, the court took the prima facie view that storing the agency's articles for training fell within section 52(1)(a), and that the outputs shown to it were not substantially similar to the originals. It was not willing to say, at that stage, that training on servers abroad falls outside Indian law. The court said its observations have no bearing on the final outcome of the suit. The agency has appealed, OpenAI has filed cross-objections, and on 8 December 2026 the Division Bench listed the matter for 15 March 2027.

The articles in that case were freely available on the agency's website. Section 52(1)(a) does not cover computer programmes, so a company training on source code should read each code licence and not assume that the ruling helps it.

**Labels on generated content.** Rule 3(3)(a) of the Information Technology (Intermediary Guidelines and Digital Media Ethics Code) Rules, 2021 (IT Rules), inserted by G.S.R. 120(E) dated 10 February 2026 with effect from 20 February 2026, opens:

> (a) Where an intermediary offers a computer resource which may enable, permit, or facilitate the creation, generation, modification, alteration, publication, transmission, sharing, or dissemination of information as synthetically generated information, it shall ensure that,— (i) it deploys reasonable and appropriate technical measures, including automated tools or other suitable mechanisms, to not allow any user to create, generate, modify, alter, publish, transmit, share, or disseminate, as the case may be, any such synthetically generated information that violates any law for the time being in force

The clause goes on to name child abuse material, non-consensual intimate imagery, false documents, content on explosives or arms, and deceptive depictions of a real person or event. For everything else, rule 3(3)(a)(ii) and (b) apply:

> (ii) every such information not covered under sub-clause (i) of clause (a) is prominently labelled in a manner that ensures prominent visibility in the visual display that is easily noticeable and adequately perceivable, or, in the case of audio content, through a prominently prefixed audio disclosure, that can be used to immediately identify that such information is synthetically generated information which has been created, generated, modified or altered using a computer resource and such information shall be embedded with a permanent metadata or other appropriate technical provenance mechanisms, to the extent technically feasible, including a unique identifier, to identify the computer resource of the intermediary used to create, generate, modify or alter such information;

> (b) the intermediary shall not enable the modification, suppression or removal of the label, permanent metadata, including the unique identifier, displayed or embedded in accordance with sub-clause (ii) of clause (a).

The definition in rule 2(1)(wa) covers audio and visual content that looks real. Plain text is outside it. Good-faith editing, ordinary documents and training material, and accessibility work are excluded on conditions. A paid setting that removes the watermark from realistic output runs against clause (b).

Rule 7 of the IT Rules gives the consequence:

> 7. Non-observance of Rules.—Where an intermediary fails to observe these rules, the provisions of sub-section (1) of section 79 of the Act shall not be applicable to such intermediary and the intermediary shall be liable for punishment under any law for the time being in force including the provisions of the Act and the Bharatiya Nyaya Sanhita, 2023 (45 of 2023).

Section 79 of the Information Technology Act, 2000 is the protection an intermediary has for content that belongs to others. Its text should be read on [India Code](https://www.indiacode.nic.in/bitstream/123456789/13116/1/it_act_2000_updated.pdf). The three-hour limit is in rule 3(1)(d), and a complaint about intimate or impersonating images must be acted on within two hours under rule 3(2)(b).

**Personal data.** Section 6(1) of the DPDP Act reads:

> 6. (1) The consent given by the Data Principal shall be free, specific, informed, unconditional and unambiguous with a clear affirmative action, and shall signify an agreement to the processing of her personal data for the specified purpose and be limited to such personal data as is necessary for such specified purpose.

Consent to answer a customer's question is not consent to train the next model on the conversation. Training should be a separate purpose, stated separately. Section 3(c)(ii) takes some public data out of the Act altogether:

> (ii) personal data that is made or caused to be made publicly available by— (A) the Data Principal to whom such personal data relates; or (B) any other person who is under an obligation under any law for the time being in force in India to make such personal data publicly available.

The exclusion turns on who published the data. A post written by the person is outside the Act. Section 8(5) then deals with security:

> (5) A Data Fiduciary shall protect personal data in its possession or under its control, including in respect of any processing undertaken by it or on its behalf by a Data Processor, by taking reasonable security safeguards to prevent personal data breach.

Under the Schedule, a breach of section 8(5) may attract a penalty of up to Rs 250 crore, and a breach of the duties on children's data in section 9 up to Rs 200 crore. See [DPDP Act compliance for startups](/dpdp-act-compliance-startups-india) and [data processor agreements](/dpdp-vendor-contract-data-processor-agreement).

**Selling models to lenders.** RBI's Guidance on Regulatory Principles for Model Risk Management, 2026, dated 3 December 2026, applies to banks, NBFCs in every layer, asset reconstruction companies and credit information companies. Paragraph 3 says:

> An RE is accountable for the outcomes of all models used by it, irrespective of whether the models are developed internally, sourced from third-parties, or a combination thereof.

Paragraph 45 says what the lender's contract with a vendor should contain:

> Contractual arrangements governing third-party models should inter alia, include provisions, for access to minimum documentation that gives reasonable understanding on design, logic, and limitations of the model and be sufficient for validation and ongoing monitoring; audit rights of the RE and its supervisory authority either directly or through external experts engaged by them, and continuity and exit arrangements.

"RE" means a regulated entity. The guidance also asks for a way to suspend or shut off an AI model, for customers to be told they are dealing with an AI system, and for a human to be available on request.

**Incidents and agents.** CERT-In's Directions of 28 April 2022, issued under section 70B(6) of the Information Technology Act, 2000, state:

> (ii) Any service provider, intermediary, data centre, body corporate and Government organisation shall mandatorily report cyber incidents as mentioned in Annexure I to CERT-In within 6 hours of noticing such incidents or being brought to notice about such incidents.

Annexure I expressly mentions systems and applications related to artificial intelligence and machine learning. Direction (iv) requires logs of all systems to be kept securely for a rolling 180 days within the Indian jurisdiction. The separate duty to report a personal data breach is covered in [data breach reporting](/data-breach-72-hours-dpdp-act).

**Claims in advertising.** Section 21 of the Consumer Protection Act, 2019 lets the Central Consumer Protection Authority order a false or misleading advertisement to be stopped or changed. It may impose a penalty of up to Rs 10 lakh on a manufacturer or endorser, and up to Rs 50 lakh for a later contravention. The full section should be read on [India Code](https://www.indiacode.nic.in/bitstream/123456789/16939/1/a2019-35.pdf). The Advertising Standards Council of India (ASCI) has also issued guidelines on AI-generated advertisements, reported to apply from 1 January 2027. Under them a label does not rescue a fabricated testimonial or an exaggerated result.

### What a business in this industry must have in place

1. A training data register: source, date, licence or terms, whether the source blocked crawlers, and whether it holds personal data.
2. For image, audio and video tools, blocking filters, a visible label or spoken disclosure, permanent metadata with a unique identifier, and no option to strip them.
3. A grievance officer, published terms and a staffed takedown process that can meet the two-hour and three-hour limits under the IT Rules.
4. A written consent step before a real person's voice or face is cloned, with a record of who gave it.
5. By 13 May 2027, a notice and consent flow that treats service and training as separate purposes, a retention rule for prompts and logs, and processor contracts with model and cloud suppliers.
6. An incident plan that covers the six-hour report to CERT-In and 180 days of logs.
7. For each agent, its own short-lived credentials, a list of permitted actions and a stop control.
8. A model file for regulated customers: design, limitations, test results, update history and exit plan.
9. Customer contracts that say who owns outputs, whether inputs may be used for training, and who bears loss from a wrong output.
10. Written assignment of code and data from employees and freelancers.

No general AI licence or registration requirement was found in Indian law as of this date.

### What other countries are doing

European Union. Regulation (EU) 2026/1744 amended the EU's Artificial Intelligence Act and entered into force on 27 July 2026. Duties for stand-alone high-risk systems moved to 2 December 2027, and those for AI inside regulated products to 2 August 2028. Generators already on the market had until 2 December 2026 to mark their output in machine-readable form, and tools that create non-consensual intimate images of identifiable people were added to the banned list.

South Korea. The AI Basic Act took effect on 22 January 2026. Users must be told in advance about high-impact or generative AI. Larger foreign operators need a local representative, for example where AI service revenue in the previous year reached KRW 10 billion. Fines are generally deferred for at least the first year.

China. Interim measures on human-like AI interaction services were issued on 10 April 2026 and applied from 15 July 2026. They require safety assessments, reminders that the user is talking to an AI, and protection for minors. App stores must check that the assessment has been done.

United States. On 24 March 2026 the Federal Trade Commission announced a proposed settlement with Air AI over earnings and refund claims, with a USD 18 million judgment that was largely suspended because the company could not pay.

For an Indian company selling abroad, marking output in both visible and machine-readable form is now expected in India and in the EU.

### What founders are worried about now

- What a new law will say. A draft consultation paper seen by ThePrint and reported on 11 December 2026 proposes graded duties, submissions for high-risk systems, access to logs and audit trails, and no defence based on the probabilistic nature of AI. It had not been officially released when reported.
- The training data appeal. Music labels, news publishers and an AI company are among those who have applied to intervene, and the next date is 15 March 2027.
- Computing power. In October 2026 founders and investors reported waits of three to four months for graphics processors.
- Vendor terms after RBI's December guidance. A young company may be asked for documents about a foundation model it did not build and cannot see inside.

### What the industry is asking for

- Nasscom dissented from the majority of the copyright committee set up by the Department for Promotion of Industry and Internal Trade. In submissions of 17 August 2025, published with the December 2025 working paper, it asked for a text and data mining exception for commercial and non-commercial use, with a machine-readable opt-out for public content.
- The Internet and Mobile Association of India (IAMAI) asked in August 2025 for the DPDP Act to be amended so that publicly available personal data can be used for training. Until then it wanted an exemption under section 17(5) for processing done solely to train or fine-tune models.
- IAMAI also asked in November 2025 for mandatory labelling to be dropped until technical standards mature, and pointed out that the draft did not separate platforms hosting other people's content from companies offering their own AI service. Labelling was notified in February 2026.
- On the draft second amendment to the IT Rules released on 30 March 2026, Nasscom asked that advisories and codes of practice should not create new duties outside the rule-making process.
- On 4 December 2026 Nasscom asked the Telecom Regulatory Authority of India to clarify how due diligence on third-party AI would work for foundation models, and which AI incidents must be recorded.

### Where the law could do more

1. The IT Rules speak to an "intermediary". A company whose own model produces the image does not fit easily into a word built for those who carry other people's content. A short clarification on which duties apply to a model maker, an application built on it and a hosting platform would settle who labels.
2. The labelling duty would be easier to meet with a published technical standard. "To the extent technically feasible" is a fair qualification, but a small company has no way to know in advance what will be accepted.
3. Whether training is permitted now depends on reading "private or personal use, including research" into a commercial setting. Whichever policy is chosen, it is better stated in the Copyright Act.
4. The DPDP Act gives a person a right to erasure without saying what that means for a trained model. Guidance on when filtering, retraining or deletion from the source set is enough would help both sides before May 2027.
5. Several regulators are writing AI requirements separately. A common model document accepted by RBI, the telecom regulator and others would spare a ten-person company from preparing the same file in different formats.

### Sources

- [Ministry of Electronics and Information Technology, IT Rules, 2021, updated as on 10 February 2026](https://www.meity.gov.in/static/uploads/2026/03/0b576f2071694b52e4cd6bb1b6dfab1e.pdf)
- [Gazette notification G.S.R. 120(E), 10 February 2026](https://www.meity.gov.in/static/uploads/2026/02/f55fe52418b03f58b0669f6a8bc03b6d.pdf)
- [The Digital Personal Data Protection Act, 2023](https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf)
- [The Copyright Act, 1957, as on 15 June 2026 (India Code)](https://www.indiacode.nic.in/indiacode/bitstream/123456789/1367/1/A195714.pdf)
- [The Information Technology Act, 2000 (India Code)](https://www.indiacode.nic.in/bitstream/123456789/13116/1/it_act_2000_updated.pdf)
- [The Consumer Protection Act, 2019 (India Code)](https://www.indiacode.nic.in/bitstream/123456789/16939/1/a2019-35.pdf)
- [RBI, Guidance on Regulatory Principles for Model Risk Management, 2026, 3 December 2026](https://rbi.org.in/scripts/bs_viewcontent.aspx?Id=5240)
- [CERT-In, Directions under section 70B(6), 28 April 2022](https://www.cert-in.org.in/PDF/CERT-In_Directions_70B_28.04.2022.pdf)
- [Delhi High Court, ANI Media v. OpenAI, CS(COMM) 1028/2024, judgment of 24 July 2026 (copy at Supreme Court Observer)](https://www.scobserver.in/wp-content/uploads/2026/08/DHC-OpenAI-v-ANI-Judgement.pdf)
- [Delhi High Court, FAO(OS)(COMM) 237/2026, order of 8 December 2026 (copy at Bar and Bench)](https://images.assettype.com/barandbench/2026-12-17/ehqebd3z/ANI_Media_Private_Limited_v_OpenAI_OPCO_LLC.pdf)
- [Department for Promotion of Industry and Internal Trade, Working Paper on Generative AI and Copyright, Part 1, December 2025](https://openfuture.eu/wp-content/uploads/2026/02/251208one_nation_one_license_one_payment.pdf)
- [Nasscom to the Telecom Regulatory Authority of India, 4 December 2026](https://www.trai.gov.in/sites/default/files/2026-12/NASSCOM_08122026.pdf)
- [US Federal Trade Commission, Air AI settlement, 24 March 2026](https://ftc.gov/news-events/news/press-releases/2026/03/air-ai-its-owners-will-be-banned-marketing-business-opportunities-settle-ftc-charges-company-misled)
- [US International Trade Administration, South Korea AI Basic Act](https://www.trade.gov/market-intelligence/south-korea-ai-basic-act)
- [ThePrint, draft paper on AI regulation, 11 December 2026](https://theprint.in/india/governance/draft-paper-on-ai-regulation-govt-body-may-gather-intel-firms-cant-blame-ais-probabilistic-nature/3124298/)
- [Business Today, OpenAI's challenge on offshore training, 30 November 2026](https://businesstoday.in/technology/news/story/openai-says-indian-copyright-law-cannot-govern-overseas-ai-training-challenges-delhi-hc-ruling-570304-2026-11-30)
- [Inc42, CERT-In on unauthorised AI agent access, 16 October 2026](https://inc42.com/buzz/cert-in-flags-unauthorised-ai-agent-access-to-indian-organisations-systems/)
- [Communications Today, delays in GPU supply, 26 October 2026](https://www.communicationstoday.co.in/indias-ai-companies-face-lengthy-gpu-delays-despite-access-to-capital/)
- [The Pioneer, data protection test in 2027, 1 October 2026](https://dailypioneer.com/news/indias-ai-push-gathers-pace-data-protection-test-in-2027)
- [BananaIP, Delhi High Court personality rights order of 20 March 2026, CS(COMM) 275/2026](https://www.bananaip.com/intellepedia/personality-rights-interim-injunction-sonakshi-sinha-ai-chatbots/)
- [Inc42, IAMAI on the DPDP Act and AI training, 8 August 2025](https://inc42.com/buzz/iamai-flags-concerns-over-dpdp-act-clause-impacting-ai-model-training)
- [Inc42, IAMAI on draft labelling rules, 14 November 2025](https://inc42.com/buzz/iamai-raises-red-flags-on-meitys-draft-ai-labelling-rules/)
- [Economic Times via inkl, Nasscom on the draft second amendment to the IT Rules](https://www.inkl.com/news/it-rules-amendments-may-create-obligations-outside-law-nasscom)
- [Exchange4media, ASCI guidelines on AI-generated advertising, 29 September 2026](https://www.exchange4media.com/advertising-news/asci-issues-guidelines-on-responsible-labelling-of-ai-generated-ad-content-158710.html)
- [Analytics India Magazine, ASCI guidelines apply from 1 January 2027](https://analyticsindiamag.com/ai-news/asci-issues-new-guidelines-for-ai-generated-ads-and-creator-consent)
- [White and Case, EU AI Omnibus enters into force, 4 August 2026](https://www.whitecase.com/insight-alert/eu-ai-omnibus-enters-force-amending-ai-act)
- [Latham and Watkins, China's rules for AI companion services](https://www.lw.com/en/insights/china-introduces-rules-for-ai-companion)

This page is general information and not legal advice.

[All industries](/law-by-industry)
