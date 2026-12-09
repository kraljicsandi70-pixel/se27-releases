# SE 27 – Privacy Policy

*Last updated: 9 December 2026 · applies to SE 27 version 1.0.0 (build 191.40.0.10) and later, including the free Early Access*

**Who is responsible.** SE 27 is developed and published by **Sandi Kraljić**, a private individual in Croatia, under the brand name **SK Digital Solutions** ("we", "us"). SK Digital Solutions is a brand name, not a registered company. Contact for everything related to SE 27 and your data: **skdigital.support@gmail.com**.

**The short version.** SE 27 runs on your PC and reads your Football Manager 27 save **locally**. We never receive your save, your players, your staff or any other game data. You don't need an account. The app contains **no advertising, no tracking and no third-party analytics**. The only statistics we keep are anonymous daily counters (section 1c). The app connects to the internet only in the situations listed in section 1.

## 1. When the app connects to the internet

| When | What is sent | Who receives it | Why (legal basis) |
|---|---|---|---|
| **At start-up and every 6 hours while the app is open** – update check | A request for a small signed version file. Like any web request it reveals your **IP address** and basic technical data (time, software identifier). No licence key, device identifier or save data. An installer is downloaded only when you click to download an update. | GitHub, Inc. (USA), which hosts our release files at github.com/kraljicsandi70-pixel/se27-releases | Legitimate interest in delivering compatibility and security updates (GDPR Art. 6(1)(f)) |
| **During the free Early Access only** (until the end of 26 December 2026, Croatian time) – at start-up and then about every 45 minutes | A pseudonymised device identifier (section 1a) and a random one-time value | Our licence service hosted by Supabase in the EU (Frankfurt, Germany) | Providing the free Early Access you use (Art. 6(1)(b)); preventing misuse (Art. 6(1)(f)) – see section 1c |
| **When you activate Premium**, and about once a day while you are online with Premium | Your **licence key** and the pseudonymised device identifier (section 1a) | Our licence service on Supabase, EU (Frankfurt). The service checks the key with **Gumroad, Inc.** (licence key and product ID only) | Performance of the contract – verifying your purchase and the 3-computer limit (Art. 6(1)(b)) |
| **Only if you click Send online and confirm** – bug report | A predefined problem category, app version, app section, severity and a random report ID – not your description or logs (section 3) | Our bug-report service on Supabase, EU (Frankfurt) | Your consent (Art. 6(1)(a)) |
| **When you click "Join the Premium waitlist" during Early Access** | Your browser opens our Gumroad page; the app also sends an empty notification so we can count the click (no identifier) | Gumroad, Inc. (the page); our Early Access service (the count) | Your request; legitimate interest in anonymous campaign statistics (Art. 6(1)(f)) |
| **Only when you open a link** (Buy Premium, Discord, help pages) | Your browser opens the page | The operator of that page | Your request |

Premium keeps working offline. After 30 days without a successful check the app shows a reminder. After 60 days without one, Premium pauses until the app can check again.

## 1a. Pseudonymised device identifier (Early Access and Premium)
The **free edition** does not use a device identifier. **Early Access and Premium** do:

- **What it is.** The app computes a one-way hash (SHA-256 with an app-specific salt) of your Windows installation ID ("MachineGuid") and sends only that hash. Our service cannot turn it back into the original ID. Because it still singles out one Windows installation, **we treat it as personal data** (pseudonymised data under GDPR).
- **Why.** Early Access uses it so that one computer keeps one Early Access entry and to prevent misuse (section 1c). Premium uses it to enforce the limit of **3 computers** per licence and to let you re-activate the same computer without using up another slot.
- **What we store for Premium:** the Gumroad sale ID together with the device hashes of up to 3 computers. We do **not** store your name or email in the licence service.
- **Premium retention.** Device records are kept while your Premium licence is active. A device released through support is marked as released. When our service registers a refund, a lost chargeback or a permanent revocation, the device records of that sale are deleted by an hourly job 90 days after that registration, so support can still handle questions about it. The service registers a refund or chargeback when your app next checks the licence, or when we record it through support. A chargeback still under review is kept until it is decided. You can always ask us to release a device or delete your device records; this may require re-activation, subject to the 3-computer limit.

## 1b. IP addresses
Any internet connection reveals your IP address.

- **Server logs.** Our hosting provider (Supabase) records IP addresses in technical logs of requests to our licence, Early Access and bug-report services. Supabase states that, on the plan we use, API and database logs are available for **1 day**. We use them only for security, abuse prevention and troubleshooting (Art. 6(1)(f)). Supabase may also process connection data for the security of its own platform, under its own policies.
- **Anti-abuse counters.** For Premium activation we keep counters made from one-way keyed hashes of the IP address and of the licence key, in 15-minute windows (at most 10 attempts per window). Old counters are removed during later activation requests, so a counter normally disappears within about a day but can remain longer if no new activation follows. For Early Access, a keyed hash of the IP address is counted per day only when a computer joins Early Access for the first time (at most 24 per day); these counters are deleted by an hourly job after the day they relate to.
- **GitHub** sees your IP address when you download SE 27 or the app checks for updates (section 5).

## 1c. Early Access (temporary Premium until the end of 26 December 2026, Croatian time)
- **What is sent.** At start-up and then about every 45 minutes: the pseudonymised device identifier (section 1a) and a random one-time value. No licence key, name, email or save data.
- **What we keep.** A further keyed hash of the device identifier linked to a random Early Access ID, so the same computer keeps the same entry; the daily IP counter described in section 1b; and **anonymous daily totals** (number of computers that joined Early Access and number of waitlist-button clicks per day). The totals identify no one.
- **How long.** Device entries are deleted by an hourly job once the campaign has ended (from 27 December 2026, 00:00 Croatian time). The anonymous daily totals contain no personal data and are kept for statistics.
- **Without internet** the app continues in the free edition. Early Access ends at the latest 60 minutes after the last successful check, and never later than the end of the campaign. Early Access writes no licence file to your PC. Nothing is charged and nothing converts into a paid licence.

## 2. Data stored on your PC
In `%LOCALAPPDATA%\FM27 Scouting`:
- your settings and shortlists;
- local analysis data;
- update installers you chose to download (in the `updates` folder);
- if you have Premium, a licence file with your key, the signed confirmation from our service and the time of the last check.

These files stay on your PC until you delete them. We cannot access them.

## 3. Bug reports
**Report a bug** has two separate options:

- **Save report… (local ZIP).** Creates a file on your PC with the description you typed and, if you tick the box, redacted error logs. Email addresses and file paths are replaced with placeholders. Your licence key and licence file are never included. Nothing is sent – you decide whether to email the file to us.
- **Send online…** First shows you exactly what will be sent and asks for your consent. If you click **Yes**, the app sends only a predefined category (for example "Feature issue" or "Startup or save-open failure"), the app version, the app section you were in, the severity and a random report ID. **Your description, the steps you typed and the error logs are not sent online.** If you click **No**, nothing is sent.

We do not store your IP address with an online report (server logs: section 1b). Online reports older than 90 days are deleted when the next online report is received, so a report can remain longer than 90 days if no new report arrives. You can ask us to delete a report at any time.

## 4. Purchases, waitlist and community
- **Purchases.** Premium is sold through **Gumroad, Inc.**, which acts as merchant of record: Gumroad sells to you and handles payment, tax and invoicing under its own terms and privacy policy. We receive the order data Gumroad provides to sellers (name, email, country, purchase details, licence key) and use it to deliver your licence, provide support and handle refunds (Art. 6(1)(b)), and to meet our legal obligations (Art. 6(1)(c)).
- **Waitlist (optional).** If you join our Premium waitlist on Gumroad, Gumroad stores your email address and shares it with us. We use it only to tell you when Premium launches and about major releases – never for anything else, and we never sell it. Legal basis: your consent (Art. 6(1)(a)); you can unsubscribe from any email or by writing to us. Joining creates no obligation to buy. We may export the list from Gumroad and send the launch email ourselves from skdigital.support@gmail.com; the list is not shared with anyone else.
- **Discord.** If you use our Discord server, Discord processes your messages under its own privacy policy. Please do not post licence keys or save files there.

## 5. Service providers and international transfers
| Provider | Role | Location and transfer safeguard |
|---|---|---|
| **Supabase** (Supabase Pte. Ltd. and Supabase, Inc.) | Our processor: hosts the licence, Early Access and bug-report services | Data hosted in the EU (Frankfurt, Germany). Where Supabase or its sub-processors access data from outside the EEA (Singapore, USA), Supabase relies on the EU Standard Contractual Clauses incorporated in its Data Processing Addendum. |
| **GitHub, Inc.** (USA) | Hosts the download and update files; processes your IP address as an independent controller under the GitHub Privacy Statement | GitHub states that it relies on the EU Standard Contractual Clauses and complies with the EU-U.S. Data Privacy Framework (GitHub Privacy Statement). |
| **Gumroad, Inc.** (USA) | Merchant of record for purchases and host of the waitlist; independent controller under its own privacy policy; shares order and waitlist data with us | Data you give Gumroad is collected by Gumroad directly; see Gumroad's privacy policy. |
| **Google LLC** (USA) | Provides the Gmail mailbox skdigital.support@gmail.com that receives support emails | Google is certified under the EU-U.S. Data Privacy Framework (Commission adequacy decision (EU) 2023/1795). |
| **Discord Inc.** (USA) | Only if you use our Discord server; independent controller | See Discord's privacy policy. |

## 6. Retention summary
- Early Access device entries: until the campaign ends (section 1c). Early Access daily IP counters: deleted after their day.
- Premium device records: section 1a. Premium anti-abuse counters: section 1b.
- Supabase server logs: 1 day on our current plan (section 1b).
- Online bug reports: section 3.
- Support emails and emailed bug-report ZIPs: 24 months after the issue is closed, then deleted.
- Purchase records we receive from Gumroad: as long as Croatian tax and accounting law requires.
- Waitlist: until you unsubscribe, or until the Premium launch announcement has been sent and the list is no longer needed, whichever comes first.
- Files on your PC: until you delete them.

## 7. Your rights
You can request access, rectification, erasure, restriction or portability of your data, and you can object to processing based on legitimate interest, by emailing skdigital.support@gmail.com. Where processing is based on consent, you can withdraw consent at any time without affecting earlier processing. Because we only hold pseudonymised device hashes, we may ask for information that lets us find your data, such as your Gumroad sale ID. Early Access entries cannot be linked to you by name; they are deleted automatically when the campaign ends. You can lodge a complaint with the Croatian data protection authority, AZOP (azop.hr), or the authority in your country.

## 8. Children
SE 27 is not directed at children under 16.

## 9. Changes
We will publish changes on this page, with a new "Last updated" date, and mention significant changes in the release notes.

---

# SE 27 – Terms of Use (End User Licence Agreement)

*Last updated: 9 December 2026*

1. **Parties.** These terms are between you and Sandi Kraljić, a private individual in Croatia publishing SE 27 under the brand name SK Digital Solutions ("we"). Contact: skdigital.support@gmail.com. By installing or using SE 27 you accept these terms.
2. **Licence.** We grant you a personal, non-exclusive, non-transferable licence to use SE 27.
   - **Free edition:** free of charge, no time limit.
   - **Early Access:** temporary access to Premium features free of charge while you are online, until the end of 26 December 2026 (Croatian time). It does not create a paid licence and nothing is charged.
   - **Premium** (when offered for sale): a one-time purchase (€9.99 plus VAT where applicable, no subscription) that unlocks Premium features with a licence key on up to **3 computers** you own or control. Premium covers SE 27 for Football Manager 27 **including all of its updates**. A version for a future Football Manager edition may be a separate product.
3. **Restrictions.** You may not resell, share or publish licence keys, circumvent licence checks, or redistribute the software except by linking to our official download page.
4. **Independence.** SE 27 is an independent product. It is **not affiliated with, endorsed, sponsored or approved by Sports Interactive Ltd. or SEGA**. "Football Manager" and "FM" are their trademarks and are used only to describe compatibility. You are responsible for following the terms of Football Manager and of any online or shared career you take part in.
5. **Read-only.** SE 27 is designed only to read save files. It does not modify the game, saves or game memory.
6. **Open-source components.** SE 27 includes open-source components listed in `THIRD-PARTY-NOTICES.txt`, under their own licences. Nothing in these terms limits your rights under those licences. In particular, for the Qt / PySide6 libraries licensed under the **GNU LGPL v3**, you may replace them with modified versions and reverse-engineer them to the extent needed to debug such modifications. Their source code is published next to each release.
7. **No guaranteed results.** SE 27 provides analysis and suggestions based on data in your save. They are opinions, not guarantees of results in the game.
8. **Updates and compatibility.** We release updates to keep SE 27 working with FM27 patches and to fix defects. We make reasonable efforts but cannot guarantee compatibility with every future game patch. If a new game patch changes the save format, the app may show that the save is not supported until an update is available.
9. **Warranty and liability.** We provide SE 27 with the care of a diligent developer. Your statutory rights as a consumer, including the rights for digital content that does not conform to the contract, are not affected. To the extent permitted by law, we are not liable for indirect damage or for loss of game progress, because SE 27 never writes to your saves. Nothing in these terms excludes or limits liability for damage caused intentionally or through gross negligence, for injury to life, body or health, or any liability that cannot be excluded under mandatory law.
10. **End of the Premium licence.** The Premium licence ends if the purchase is refunded or charged back, or if the key is shared in breach of section 3. The app then returns to the free edition.
11. **Governing law.** Croatian law. If you are a consumer, you keep the protection of the mandatory law of your country of residence.
12. **Contact.** skdigital.support@gmail.com

---

# SE 27 – Refund Policy

*Applies once Premium is offered for sale. Early Access and the free edition are free of charge.*

**30-day money-back guarantee.** If SE 27 Premium isn't right for you, email skdigital.support@gmail.com within **30 days** of purchase, from your purchase email or with your Gumroad receipt. We will refund you in full through Gumroad.

- After a refund, Premium is removed: the app returns to the free edition the next time it checks the licence online.
- Refunds go to the original payment method; the timing depends on your bank or payment provider.
- This policy is in addition to your statutory rights as a consumer, including your rights for digital content that does not conform to the contract.
