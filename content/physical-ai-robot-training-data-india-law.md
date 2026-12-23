# Physical AI Training Data from India: What the Law Requires

## Robots learn from recordings of people at work, and much of that recording now happens in India

Physical AI is the name given to AI that works in the real world: humanoid robots, warehouse arms and machines that fold, sort, cook and assemble. The companies building it, most of them in the United States, need recordings of human hands doing ordinary work, in very large volumes. Through 2026 India became one of the main places where those recordings are made, in factories, kitchens and homes. This page sets out why the data is needed, how the trade works and what Indian law asks of the companies that buy the data, the companies that collect it and the businesses that host the cameras.

### Why text does not train a robot

A language model learned from the internet, which holds billions of pages of text and images that people had already produced. A robot needs something the internet does not hold: a record of the movement itself. That means the angle of a wrist, the grip on a tool, the force applied and the small corrections a person makes halfway through a task. Researchers put it as robotics having no internet of its own.

Text can tell a robot what a shirt is. It cannot tell the robot how much to pull the cloth while folding it. That knowledge has to be recorded from the physical world, one task at a time.

The numbers show the gap. The largest open robot dataset holds about one million recorded movements, against more than five billion image and text pairs in a standard image dataset. Epoch AI's analysis found that the largest robot manipulation models use about one per cent of the computing power that frontier AI models use in other fields, because the data runs out first.

There are three ways to get the data. A person can operate a robot remotely while it is recorded, which is accurate, slow and costly. A computer can simulate the task, which is cheap and often fails on real objects. Or a person can wear a camera while doing the work, which the industry calls egocentric data. A June 2026 study found that models pre-trained on this first-person human video did better on real robot tasks than models trained on the same amount of robot data. That finding is why demand moved to head-mounted cameras.

### The United States: where the money and the demand are

Funding for robotics and physical AI has set records. PitchBook figures quoted by Sapphire Ventures put venture funding for physical AI at $12.7 billion in 2024 and $21.8 billion in 2025. The Financial Times, citing PitchBook, reported nearly $48 billion raised in 2026, and described the hunt for data as the main constraint on the sector.

The largest rounds went to American companies building the models and the machines, among them Figure, Skild AI and Physical Intelligence. A second layer of companies has grown up to supply them with data. Bessemer Venture Partners estimates that the industry will spend more than $3 billion on robot training data over two years.

Washington has also taken up robotics as a question of industrial policy and national security. The Commerce Department consulted robot makers during 2026, and a White House proclamation on imports of robotics and industrial machinery followed in October 2026.

For an Indian business the point is simple. The buyers are well funded, they are in a hurry and most of them are outside India.

### India as the source of the data

India has the three things this trade needs: a very large workforce doing manual work, low collection costs and an existing data-services industry.

The collection takes several forms. Factory workers wear small cameras on headbands while stitching or assembling. Home-service workers wear them while cleaning and cooking in customers' homes. Individuals record their own kitchens for an hourly fee. Purpose-built studios stage bedrooms and kitchens for recording.

Reported prices give a sense of the margins. One worker told AFP she earns Rs 250 for an hour of video. Inc42 reported a garment worker receiving about Rs 400 a day, a collector paying a factory Rs 450 to 500 an hour, and annotated footage selling to robotics labs abroad at $15 to $50 an hour.

The companies involved include American startups collecting through Indian partners, Indian data-services firms that have added first-person video to their work, and new Indian startups built only for this. Humyn Labs of Bengaluru raised $47 million in November 2026 to supply American robotics companies. Human Archive, a San Francisco startup, raised $8.2 million and has reported more than 1,000 headsets in use in India.

### Where it went wrong in 2026

In April 2026 a video of garment workers in Gurugram wearing head-mounted cameras spread widely. Reporters who followed it up said that workers had not been told what the footage was for, and that permission had been taken from factory management and not from the people wearing the cameras. A later investigation across six factories in five states reported that the factories were paid for the recordings and the workers were not.

In May 2026 a home-services platform drew criticism over recordings made inside customers' homes for AI training. On 12 November 2026 the Ministry of Electronics and Information Technology called home-services platforms and robotics companies to a meeting. As reported by The Economic Times, it asked for their procedures on consent, on storage, on the privacy of family members caught on camera and on the sale of Indian household data to developers abroad.

No rule specific to this trade has been issued so far. The general law already covers most of it.

### Is first-person video personal data?

Usually, yes. Section 2(t) of the Digital Personal Data Protection Act, 2023 (DPDP Act) reads:

> (t) "personal data" means any data about an individual who is identifiable by or in relation to such data;

A camera on a worker's head records more than her hands. It records the faces and voices of co-workers, name badges, the inside of a customer's home, family members and children, and sometimes a phone screen or a document. Each file also carries the wearer's identity in the collector's own records, because she has to be paid. Blurring faces on the device before the file leaves it reduces the exposure. It does not remove it where the person can still be identified from the rest of the footage or from the records kept with it.

### Who answers for the data: the buyer, the collector or the host

The Act places its duties on the "Data Fiduciary". Section 2(i) of the DPDP Act reads:

> (i) "Data Fiduciary" means any person who alone or in conjunction with other persons determines the purpose and means of processing of personal data;

In this trade there are usually three parties: the lab that wants the data, the company that collects it, and the factory or platform whose workers wear the cameras. Which of them decides the purpose and the means is a question of fact. A lab that specifies the tasks, the camera, the format and the use is not easily described as a mere customer.

Section 3 of the DPDP Act sets the territorial reach. Its first two clauses read:

> 3. Subject to the provisions of this Act, it shall— (a) apply to the processing of digital personal data within the territory of India where the personal data is collected–– (i) in digital form; or (ii) in non-digital form and digitised subsequently; (b) also apply to processing of digital personal data outside the territory of India, if such processing is in connection with any activity related to offering of goods or services to Data Principals within the territory of India;

Recording in India is processing in India, so the collection stage is covered whoever directs it. How far the Act follows the footage into a training run abroad has not been tested. A foreign buyer should not plan on the assumption that it stays outside.

Contracts do not move the responsibility. Section 8(1) of the DPDP Act reads:

> 8. (1) A Data Fiduciary shall, irrespective of any agreement to the contrary or failure of a Data Principal to carry out the duties provided under this Act, be responsible for complying with the provisions of this Act and the rules made thereunder in respect of any processing undertaken by it or on its behalf by a Data Processor.

A clause that asks the factory to "provide the data with consent" therefore protects the buyer far less than it appears to.

### Consent has to come from the person recorded

Section 6(1) of the DPDP Act reads:

> 6. (1) The consent given by the Data Principal shall be free, specific, informed, unconditional and unambiguous with a clear affirmative action, and shall signify an agreement to the processing of her personal data for the specified purpose and be limited to such personal data as is necessary for such specified purpose.

"Data Principal" is the Act's term for the person the data is about. Permission from an employer is not her consent. Consent to be recorded for quality checks is not consent to train a robot, because consent is tied to the purpose stated in the notice. A customer who agrees to a recorded cleaning session has not agreed for her family.

Section 6(4) of the DPDP Act adds a right to withdraw:

> (4) Where consent given by the Data Principal is the basis of processing of personal data, such Data Principal shall have the right to withdraw her consent at any time, with the ease of doing so being comparable to the ease with which such consent was given.

A trained model cannot easily forget one person's footage. Anyone building on consent needs a workable answer to a withdrawal before the first file is collected.

### Can a factory rely on the employment ground?

Section 7(i) of the DPDP Act allows processing without consent:

> (i) for the purposes of employment or those related to safeguarding the employer from loss or liability, such as prevention of corporate espionage, maintenance of confidentiality of trade secrets, intellectual property, classified information or provision of any service or benefit sought by a Data Principal who is an employee.

This is the ground most hosts will reach for, and it is a weak fit. Selling footage of a worker to a third party for AI training is hard to describe as a purpose of her employment. The clause speaks of an employee, and gig workers on a home-services platform are generally not employees. It does not reach customers or bystanders at all. The limits of the clause have not been tested before the Data Protection Board or a court. Our note on [employee data under the DPDP Act](/dpdp-act-employee-data-hr) covers the clause in more detail.

### The dates, and footage collected before them

The consent and notice provisions of the DPDP Act take effect on 13 May 2027. Until then the Information Technology (Reasonable Security Practices and Procedures and Sensitive Personal Data or Information) Rules, 2011 apply, along with the right to privacy recognised by the Supreme Court in K.S. Puttaswamy v. Union of India and the ordinary law of contract.

Footage collected today will still be stored and used after that date, and storage and use are both processing. Section 5(2) of the DPDP Act deals with consent taken before commencement:

> (2) Where a Data Principal has given her consent for the processing of her personal data before the date of commencement of this Act,— (a) the Data Fiduciary shall, as soon as it is reasonably practicable, give to the Data Principal a notice informing her,–– (i) the personal data and the purpose for which the same has been processed; (ii) the manner in which she may exercise her rights under sub-section (4) of section 6 and section 13; and (iii) the manner in which the Data Principal may make a complaint to the Board, in such manner and as may be prescribed. (b) the Data Fiduciary may continue to process the personal data until and unless the Data Principal withdraws her consent.

That saving helps only where consent was in fact taken. A dataset gathered through management permission alone has nothing to carry forward, and a buyer who has paid for it holds an asset with a defect in its title.

The Schedule to the Act allows a penalty of up to Rs 250 crore for failing to take reasonable security safeguards and up to Rs 50 crore for a breach of any other provision.

### Sending the footage out of India

Almost all of this data leaves the country. Section 16(1) of the DPDP Act reads:

> 16. (1) The Central Government may, by notification, restrict the transfer of personal data by a Data Fiduciary for processing to such country or territory outside India as may be so notified.

No country has been notified so far, so transfer is open today. The DPDP Rules, 2025 also let the government specify data that a Significant Data Fiduciary must keep in India. The November 2026 meeting shows that the export of household footage is being watched. Supply contracts running beyond 2027 should say what happens if a restriction arrives.

### Labour law inside the factory

A camera worn through a shift changes the conditions under which a person works. Section 40 of the Industrial Relations Code, 2020 reads, in its main part:

> 40. No employer, who proposes to effect any change in the conditions of service applicable to any worker in respect of any matter specified in the Third Schedule, shall effect such change,— (i) without giving to the workers likely to be affected by such change a notice in such manner as may be prescribed of the nature of the change proposed to be effected; or (ii) within twenty-one days of giving such notice:

The Third Schedule to the Code lists, among other matters, wages, "introduction of new rules of discipline", "change in usage" and "rationalisation, standardisation or improvement of plant or technique which is likely to lead to retrenchment of workers". Whether a recording programme falls within these items depends on how it is run, and the point is untested. An employer that makes the camera compulsory, uses the footage to rank workers or keeps the payment for itself is on weaker ground than one that makes it voluntary and pays the worker.

Where the workers come through a contractor, the factory, the contractor and the collector each need to know who has told the workers what.

### Ownership, confidentiality and the contracts

Three contract questions come up in almost every arrangement.

1. Ownership. A recording belongs to the person who makes it unless a contract says otherwise. The chain from worker to host to collector to buyer has to be written down at each step, or the buyer's licence is only as good as its weakest link.

2. The host's own secrets. A camera on a production line records the designs, methods and order details of the factory's customers. Most supply agreements with brands forbid this. A factory that lets cameras in without checking its customer contracts may be in breach of them.

3. Warranties and indemnities. Buyers ask collectors to warrant that every hour of footage was lawfully obtained. A collector should give that warranty only if its field process can prove it, hour by hour.

### What a sound collection programme has in place

1. A notice to each recorded person in a language she reads, stating who will use the footage and for what.

2. Consent taken from her directly, recorded, and separate from her job or the service.

3. Payment that reaches the worker, with a record of it.

4. A camera that shows clearly when it is recording, and a way to switch it off.

5. Faces, voices and screens of other people removed before the footage is stored or sent.

6. A way to trace each file to its consent, so that a withdrawal can be acted on.

7. Written contracts along the whole chain covering purpose, security, deletion, onward sale and audit.

8. A check of the host's own customer contracts and standing orders before the first camera goes on.

### How this practice works on these matters

Millennium Chambers advises on Indian law for companies on each side of this trade. For labs and data buyers outside India, that means a review of the Indian collection chain behind a dataset and the terms on which it is bought. For collectors, it means consent notices in Indian languages, field procedures and contracts with hosts and buyers. For factories and platforms asked to host cameras, it means the decision whether to allow it and on what terms.

Advocate Varun Bhutani has spent close to a decade in-house with Indian companies, including a home-services platform and logistics and electric-mobility businesses that run large gig and blue-collar workforces. His column on the DPDP Act appeared in Bar & Bench in December 2026. See [India legal counsel for foreign companies](/india-legal-counsel-foreign-companies), [the DPDP practice](/dpdp-lawyer-gurugram) and [DPDP vendor contracts](/dpdp-vendor-contract-data-processor-agreement).

### Common questions

**Is it legal to record workers in India to train robots?**
It can be done lawfully. It needs a clear notice and the consent of each person recorded, taken from that person and not only from the employer, and it needs care over everyone else the camera sees.

**Does the DPDP Act apply to a company outside India that buys this data?**
Collection in India is covered by the Act. A foreign company that decides what is collected and why may be treated as the party responsible for it. The position of a buyer that only purchases a finished dataset has not been tested.

**When does the DPDP Act start to apply?**
The consent, notice and security duties take effect on 13 May 2027. Footage collected earlier and still held after that date will be subject to the Act.

**Can a factory owner give consent on behalf of workers?**
No. The Act asks for the consent of the person the data is about.

**Can the footage be sent to the United States?**
Yes, at present. The government has the power to restrict transfers to notified countries and has not used it so far.

**What should a worker's consent form say?**
Who is collecting the footage, who will use it, that it will train AI systems, whether it will leave India, what she is paid, and how she can stop.

Sources: [The Digital Personal Data Protection Act, 2023](https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf) (Ministry of Electronics and Information Technology); [The Industrial Relations Code, 2020](https://prsindia.org/files/bills_acts/acts_parliament/2020/Industrial%20Relations%20Code,%202020.pdf); [AFP report on Indian workers training AI robots](https://www.khaleejtimes.com/world/asia/india-workers-training-ai-robots-to-take-their-jobs); [Scroll on head-mounted cameras in a Gurugram factory](https://scroll.in/article/1092960/how-big-tech-is-harnessing-the-data-of-indian-factory-workers-to-train-robots); [Inc42 on India's robot-training data trade](https://inc42.com/features/india-trains-the-worlds-robots-but-at-what-cost/); [Inc42 on the Ministry's November 2026 meeting](https://inc42.com/buzz/meity-reviews-house-help-platforms-data-collection-process-for-physical-ai-training/); [TechCrunch on Humyn Labs](https://techcrunch.com/?p=3188451); [Wing on Human Archive](https://www.wing.vc/content/human-archive-the-common-crawl-for-embodied-intelligence); [Sapphire Ventures on physical AI funding](https://sapphireventures.com/blog/physical-ai-chatgpt-moment/); [Bessemer on robotics data spending](https://bvp.com/atlas/bessemer-predicts-robotics-and-physical-ai); [HumanScale study on egocentric video](https://alphaxiv.org/abs/2606.20521); [DLA Piper on the White House robotics proclamation](https://www.dlapiper.com/en/insights/publications/2026/10/white-house-issues-proclamation-on-robotics-and-industrial-machinery-top-points).

Contact: 325H, Sector 38, Cabin Number 4, Gurugram, Haryana 122001 | [info@millenniumchambers.in](mailto:info@millenniumchambers.in) | WhatsApp +91 9217648824. This page is for general information only and is not legal advice or a solicitation.
