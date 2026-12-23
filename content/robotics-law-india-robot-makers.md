# Robotics Law in India: Contracts, Liability and Imports

## India has no robotics statute, and the general law already decides most questions

Warehouse robots, inspection crawlers, hospital delivery robots and the first humanoids are now being built in India, sold to Indian factories and shipped abroad. Investors in the United States put money into physical AI early, and Indian companies are now part of the same supply chain. There is no Indian Act written for robots. Workplace safety law, consumer law, data protection law and the ordinary law of contract apply to them. This page sets out what that means for a company that makes, imports, installs or buys one.

**In short:** A robot supplier has a statutory safety duty towards the workers around the machine, an importer has an extra duty on standards, and almost everything else depends on what the contract says about uptime, injury, data and ownership.

### The supplier's own duty to keep workers safe

Many suppliers assume that safety on the shop floor is the customer's business alone. The Occupational Safety, Health and Working Conditions Code, 2020 (OSH Code), in force from 21 November 2025, places a separate duty on the supplier. Section 8(1) of the OSH Code opens:

> 8. (1) Every person who designs, manufactures, imports or supplies any article for use in any establishment shall— (a) ensure so far as is reasonably practicable, that the article is so designed and constructed in the establishment as to be safe and without risk to the health of the workers when properly used; (b) carry out or arrange for the carrying out of such tests and examination in the establishment as may be considered necessary for the effective implementation of the provisions of clause (a); (c) take steps as may be necessary to ensure that adequate information will be available— (i) in connection with the use of the article in any establishment; (ii) about the use for which such article is designed and tested; and (iii) about any conditions necessary to ensure that the article, when put to such use, shall be safe, and without risk to the health of the workers:

The Explanation to section 8 says that "article" includes plant and machinery. An industrial robot fits that description.

Whoever installs the machine has a duty too. Under section 8(6)(a) of the OSH Code, every person:

> (a) who erects or installs any article for use in a factory, shall ensure, so far as practicable, that such article so erected or installed does not make it unsafe or a risk to health when that article is used by the persons in such factory;

A system integrator that places a third party's arm in a customer's line is covered by this clause even though it did not build the arm.

### Why the manual matters

Section 8(7) of the OSH Code reads:

> (7) For the purposes of this section, an article and substance is not to be regarded as properly used, if they are used without regard to any information or advice relating to their use which has been made available by the person who has designed, manufactured, imported or supplied the article and substance.

The supplier's duty is tied to proper use, and proper use is measured against the information the supplier gave. Operating limits, exclusion zones, payload limits and training requirements should therefore be written down, handed over and acknowledged. An instruction given only orally during commissioning is hard to prove two years later.

Robots that learn raise a further point. If an update changes how the machine moves, the information handed over at installation may no longer describe it. The contract should say who approves an update, who tests it on site and who reissues the safety information.

### Importing a robot or its parts

The proviso to section 8(1) of the OSH Code deals with imported articles:

> Provided that where an article is designed or manufactured outside India, then it shall be obligatory on the part of the importer to see— (A) that the article conforms to the same standards of such article manufactured in India; or (B) if the standards adopted in the country outside India for the manufacture of such article is above the standards adopted in India, that the article conforms to such standards in such country; (C) if there is no standard of such article in India, then, the article conforms to the standard adopted in the country from where it is imported at its national level.

A company that brings in arms, actuators or complete robots should hold the conformity papers for each model and be able to say which of the three limbs it relies on.

Many guides still say that listed machinery must carry Bureau of Indian Standards certification from 1 September 2026. That is out of date. The Machinery and Electrical Equipment Safety (Omnibus Technical Regulation) Order, 2024 was rescinded with immediate effect by the Ministry of Heavy Industries through S.O. 239(E) dated 14 January 2026, published on 16 January 2026. The duty in section 8 of the OSH Code remains. Batteries, chargers and radio modules inside a robot have approval requirements of their own, which have to be checked for each component.

### When a robot injures someone at work

The employer answers first. Section 6(1) of the OSH Code requires every employer, among other duties, to:

> (a) ensure that workplace is free from hazards which cause or are likely to cause injury or occupational disease to the employees;

> (d) provide and maintain, as far as is reasonably practicable, a working environment that is safe and without risk to the health of the employees;

A serious accident has to be reported, and the injured worker may claim compensation from the employer or benefits under the Code on Social Security, 2020. The employer will then look to the supplier, and that is where the contract is tested.

A limitation of liability clause binds the two companies that signed it. It does not bind the injured worker, who was not a party, and it does not remove a duty under the OSH Code. Four things decide how the loss is shared between the companies:

1. The indemnity, and whether it covers injury caused by the machine, by the integration or by the operator.
2. The logs. Whoever controls them controls the evidence. The contract should give both sides access after an incident and forbid deletion.
3. Insurance held by each side, and whether the policy covers autonomous equipment.
4. The record of training and of any safety feature that was switched off.

### Selling a robot, or renting it by the month

Robots are often supplied as a service, with a monthly fee and ownership staying with the supplier. The terms that cause disputes are usually these:

- What counts as uptime, who measures it and what the customer gets when it is missed.
- Site conditions the customer must provide, such as floor quality, network and charging.
- Acceptance tests at the start, with numbers in them.
- Remote access, and who may stop the machine from a distance.
- Return, damage and loss of a robot that sits in the customer's building.
- What happens to maps, recordings and learned settings at the end.

A pilot needs its own short agreement. Many disputes start with a pilot that became a full deployment without anyone signing new terms.

### Product liability and who counts as a consumer

Section 84(1) of the Consumer Protection Act, 2019 reads:

> 84. (1) A product manufacturer shall be liable in a product liability action, if— (a) the product contains a manufacturing defect; or (b) the product is defective in design; or (c) there is a deviation from manufacturing specifications; or (d) the product does not conform to the express warranty; or (e) the product fails to contain adequate instructions of correct usage to prevent any harm or any warning regarding improper or incorrect usage.

The Act protects consumers, and its definition leaves out a person who obtains goods for resale or for a commercial purpose. A factory that buys an arm for its production line will usually have to rely on its contract. The position is different for a robot sold to a household, and section 84 will matter more as home robots arrive. Clause (e) is another reason to take the manual seriously.

### When the part that failed belongs to someone else

A humanoid maker buys actuators, hands, cameras and software from different companies. If an actuator fails inside another company's robot, the final customer looks to the brand on the machine, and the brand looks down the chain. A component supplier should settle in writing:

- The specification and duty cycle the warranty is given for.
- How a failure is investigated, and who keeps the failed part.
- Whether the liability cap covers a recall of the finished robot.
- Whether it is named to the final customer at all.

### Who owns the design and what the robot learned

Employees and contractors are treated differently. The copyright in work made by an employee in the course of employment generally belongs to the employer. A freelance engineer or an outside design house keeps the copyright unless it is assigned in writing. Many hardware startups find this gap during a funding round.

Algorithms, and computer programs as such, are excluded from patent protection by the Patents Act, 1970, so a robotics patent has to be framed around the machine or the technical effect. Drawings, control parameters and training methods are often better protected as confidential information, which works only if the agreements and the access controls exist.

Data that a robot collects at a customer's site needs a clause of its own. The supplier wants to improve its model with it. The customer may see its layout and throughput as a trade secret. Silence in the contract does not settle the point for either side.

### Building in India and selling abroad

Many robotics companies have a parent or a sales company in the United States or Singapore and the engineering team in India. The agreement between the group companies should say who owns the intellectual property created in India, how the Indian company is paid, and who gives the warranty to the foreign customer. Transfer pricing and foreign exchange rules apply to those payments. A foreign investor's lawyers will ask for this agreement early.

### Cameras on robots

A robot that moves through a hospital, a warehouse or a street records people. Where a person can be identified from the recording, it is personal data under the Digital Personal Data Protection Act, 2023 (DPDP Act), whose main duties begin on 13 May 2027. The questions to settle before deployment are who decides why the video is kept, how long it is kept, who can watch it remotely, and whether it is used to train a model. Systems that watch drivers or operators for fatigue raise the same questions about employees.

Two other pages cover this in detail: [physical AI training data from India](/physical-ai-robot-training-data-india-law) and [employee data under the DPDP Act](/dpdp-act-employee-data-hr). For a supplier that handles video for its customers, see [data processor agreements](/dpdp-vendor-contract-data-processor-agreement).

### Papers to have ready before the first deployment

1. A supply or service agreement with acceptance tests, uptime and a liability clause that deals with injury.
2. A site safety note and operating limits, signed for by the customer.
3. Training records for each operator.
4. Conformity papers for every imported model and critical part.
5. Intellectual property assignments from every founder, employee, freelancer and design house.
6. Back-to-back warranties from component suppliers.
7. A written position on video and logs: purpose, period, access and deletion.
8. An incident plan that preserves the logs and names who informs whom.

### How this practice works on these matters

Millennium Chambers advises robot makers, integrators, component suppliers and the businesses that deploy the machines on Indian law: supply and service agreements, safety documentation, imports, group-company agreements, data protection and disputes. Advocate Varun Bhutani has worked in-house with logistics and electric-mobility companies running large vehicle fleets, where his work included road-safety procedures and accident matters. See [India legal counsel for foreign companies](/india-legal-counsel-foreign-companies) and [practice areas](/startup-corporate-law-practice-areas-gurugram).

### Common questions

**Is there a robotics law in India?**
There is no Act dedicated to robots. The OSH Code, the Consumer Protection Act, the DPDP Act, intellectual property law and the law of contract apply to them.

**Who is liable if a robot injures a factory worker in India?**
The employer has the first duty to the worker. The designer, manufacturer, importer, supplier and installer each have duties of their own under section 8 of the OSH Code. How the cost is shared between the companies depends on their contract and the evidence.

**Does an imported robot need BIS certification?**
The order that would have required it for listed machinery was rescinded in January 2026. The importer must still see that the robot conforms to the standards described in section 8 of the OSH Code. Individual components such as batteries may have separate requirements.

**Can a supplier limit its liability in the contract?**
It can do so against its customer, within the limits of the law of contract. The clause does not bind an injured worker and does not remove statutory duties.

**Does the DPDP Act apply to video recorded by a robot?**
Yes, where a person can be identified from it. The main duties take effect on 13 May 2027, and footage still held on that date will be covered.

Sources: [The Occupational Safety, Health and Working Conditions Code, 2020](https://prsindia.org/files/bills_acts/acts_parliament/2020/Occupational%20Safety,%20Health%20And%20Working%20Conditions%20Code,%202020.pdf) (Gazette text, PRS Legislative Research); [Section 84 of the Consumer Protection Act, 2019](https://www.advocatekhoj.com/library/bareacts/consumerprotection2019/84.php); [Ministry of Heavy Industries, notice of withdrawal of the machinery safety order, 16 January 2026](https://heavyindustries.gov.in/machinery-and-electrical-equipment); [The Digital Personal Data Protection Act, 2023](https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf) (Ministry of Electronics and Information Technology).

Contact: 325H, Sector 38, Cabin Number 4, Gurugram, Haryana 122001 | [info@millenniumchambers.in](mailto:info@millenniumchambers.in) | WhatsApp +91 9217648824. This page is for general information only and is not legal advice or a solicitation.
