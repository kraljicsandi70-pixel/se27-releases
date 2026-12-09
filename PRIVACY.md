<!-- DRAFT: fill every [[…]] field and remove this line before the repository is made public. -->

# SE 27 – Privacy Policy

*Last updated: [[DATE]] · applies to SE 27 version 1.0.0 (build 191.40.0.10) and later, including the free Early Access*

**Who we are.** SE 27 is developed by [[LEGAL NAME – e.g. "SK Digital Solutions, obrt …, owner …"]], [[ADDRESS]], Croatia, [[OIB / registration no.]] ("we", "us"). Contact: {SUPPORT_EMAIL}.

**The short version.** SE 27 runs on your PC and reads your Football Manager 27 save **locally**. We never receive your save, your players, your staff or any other game data. The app has **no analytics, no advertising and no tracking**, and you don't need an account. The app connects to the internet only in the situations listed in section 1.

## 1. When the app connects to the internet

| When | What is sent | Who receives it | Why (legal basis) |
|---|---|---|---|
| **Each time the app starts** – update check | A standard web request for a small version file. Like any web request, it reveals your **IP address** and basic technical request data (time, software identifier). No licence key, no save data. | GitHub, Inc. (USA), which hosts our public release files at github.com/kraljicsandi70-pixel/se27-releases | Legitimate interest in delivering compatibility and security updates (GDPR Art. 6(1)(f)) |
| **When you activate Premium**, and about once a day while you are online with Premium | Your **licence key** and a **one-way hash of your Windows machine ID** (a pseudonymised device identifier – see section 1a); your IP address is technically unavoidable | Our licence server hosted by **Supabase, Inc.** in the EU (Frankfurt). The server checks the key with **Gumroad, Inc.** (licence key and product ID only) | Performance of the contract – verifying your purchase and enforcing the 3-computer limit (Art. 6(1)(b)) |
| **Only if you click Send online and confirm** | A predefined problem category, app version, app section, severity and a random report ID – not your description or logs (see section 3) | Our bug-report service on Supabase, EU (Frankfurt) | Your consent (Art. 6(1)(a)) |
| **Only when you open a link** (Buy Premium) | Your browser opens our Gumroad page | Gumroad, Inc. | Your request |

**What our licence server stores:** the Gumroad sale ID together with the hashed machine IDs of up to 3 computers, and short-lived **anti-abuse counters** made from one-way hashes of IP address and key. It does **not** store your name or email. Device records are kept for the lifetime of the licence (a support release marks a device as released). Anti-abuse counters are only needed for a short time (the limit window is 15 minutes). They are cleaned up during later use of the licence service, normally within about a day, but because clean-up runs when the service is next used, a counter can occasionally remain longer. They contain only one-way hashes. We still treat them as personal data, because they relate to a specific connection or licence.

## 1a. Device identifier and the 3-computer limit (Premium only)
The free edition and the free Early Access do not use a device identifier.

- **What it is.** When you activate Premium, the app sends a one-way hash of your Windows machine ID. We cannot turn it back into the original ID. It still singles out one computer and we store it next to your Gumroad sale ID, so **we treat it as personal data** (pseudonymised data under GDPR).
- **Why we keep it.** Your Premium licence may be used on up to **3 computers** you own or control. Storing the hashed device IDs is how we enforce that limit and how we let you activate the same computer again without using up another slot.
- **Legal basis.** Performance of the contract (GDPR Art. 6(1)(b)) – delivering the Premium licence on the agreed terms – and our legitimate interest in preventing licence misuse (Art. 6(1)(f)).
- **How long.** We keep device records for as long as your Premium licence is active. When a device is released through support, it is marked as released. After a confirmed refund, a lost chargeback or a permanent revocation, the device records of that sale are deleted automatically 90 days later (an hourly job), so that support can still handle questions about it. A chargeback that is still under review is kept until it is decided. If a licence ends in another way that our service cannot detect automatically, the records are removed after you or we confirm the closure through support.
- **Your choices.** You can ask us to release a device or to delete your device records (this may require re-activation, subject to the 3-computer limit).

## 1b. IP addresses in server logs
Any internet connection reveals your IP address. Our hosting provider (Supabase, EU – Frankfurt) records IP addresses in technical server logs for requests to the licence server, the Early Access service and the bug-report service. We use these logs only for security, abuse prevention and troubleshooting, based on our legitimate interest (Art. 6(1)(f)). The logs are kept for the period set by our hosting provider's service plan and are then deleted automatically. [[CONFIRM the current log retention for our Supabase plan in the Supabase dashboard and state it here.]] We do not combine these logs with your save data, because we never receive your save data.

## 1c. Early Access (temporary Premium until the end of 26 December 2026, Croatian time)
- **What is sent.** While the Early Access campaign runs, the app asks our licence service for a short access confirmation at start-up and then about every 45 minutes. Each request contains a hashed Windows machine ID and a random one-time value. No licence key, name, email or save data is sent.
- **What we keep.** A keyed hash of that device ID (pseudonymised personal data) linked to a random Early Access ID, so the same computer keeps the same Early Access entry; a keyed hash of the requesting IP address with a daily counter, to limit abuse; and daily totals (number of first activations, download links issued and waitlist clicks) that identify no one.
- **Why and legal basis.** To provide the free Early Access you chose to use and to prevent misuse – performance of the free licence (Art. 6(1)(b)) and our legitimate interest in preventing abuse (Art. 6(1)(f)).
- **How long.** IP counters are deleted after the day they relate to. Device entries and IP counters are deleted automatically by an hourly job after the campaign ends (27 December 2026, 00:00 Croatian time). The daily totals contain no personal data and are kept for statistics.
- **Without internet** the app continues in the free edition; access ends at the latest 60 minutes after the last successful check and never after the campaign end. Nothing is charged and nothing converts into a paid licence.

## 2. Data stored on your PC
In `%LOCALAPPDATA%\FM27 Scouting`:
- your settings;
- your shortlists;
- local analysis data;
- if you have Premium, a licence file with your key, the signed confirmation from our server and the last time it was checked.

These files stay on your PC until you delete them.

## 3. Bug reports
**Report a bug** has two separate options:

- **Save report… (local ZIP).** Creates a file on your PC with the description you typed and, if you tick the box, redacted error logs. Email addresses and file paths are replaced with placeholders. Your licence key and licence file are never included. Nothing is sent – you decide whether to email the file to us.
- **Send online…** First shows you exactly what will be sent and asks for your consent. If you click **Yes**, the app sends only:
  - a **predefined category**, for example "Feature issue" or "Startup or save-open failure";
  - the app version;
  - the app section you were in;
  - the severity (normal or critical);
  - a random report ID.

  **Your description, the steps you typed and the error logs are not sent online** – they stay in the local ZIP. If you click **No**, nothing is sent.

Online reports go to our bug-report service hosted by Supabase in the EU (Frankfurt). We do not store your IP address with the report. Reports older than 90 days are removed when the bug-report service is next used, so a report may occasionally be kept longer than 90 days if no new reports arrive. You can ask us to delete a report at any time.

## 4. Purchases
Purchases are processed by **Gumroad, Inc.** as merchant of record, under its own privacy policy. Gumroad handles payment, tax and invoicing. We receive the order data Gumroad provides to sellers (name, email, country, purchase details, licence key) and use it to deliver your licence, provide support and handle refunds.

**Launch list (optional).** If you join our launch list on Gumroad (skdigitalsolutions.gumroad.com/subscribe), Gumroad stores your email address and shares it with us. We use it only to tell you when Premium launches and about major releases – never for anything else, and we never sell it. Legal basis: your consent (Art. 6(1)(a)); you can unsubscribe from any email or by writing to us. Joining creates no obligation to buy. Because Gumroad may not yet be able to send emails for us, we may export the list from Gumroad and send the launch email ourselves from our support address ({SUPPORT_EMAIL}); the list is not shared with anyone else.

**Discord.** If you use our Discord server, Discord processes your messages under its own privacy policy. Please do not post licence keys or save files there.

## 5. Processors and international transfers
- **Supabase, Inc.** – hosting of the licence server, the Early Access service and the bug-report service, EU region (Frankfurt).
- **GitHub, Inc.** (USA) – hosting of the public download and update files. GitHub sees your IP address when you download SE 27 or when the app checks for updates, under GitHub's own privacy statement.
- **Gumroad, Inc.** – sales and licence keys, USA.

Transfers outside the EEA rely on [[Standard Contractual Clauses / EU-US Data Privacy Framework – confirm with each provider's DPA]].

## 6. Retention
- Support emails and emailed bug-report ZIPs: [[24]] months after the issue is closed. Online bug reports (category only): intended for 90 days; removed during later use of the service (see section 3).
- Purchase records: as long as required by accounting law ([[confirm for Croatia]]).
- Licence server records: see section 1.
- Launch list: until you unsubscribe, or until we no longer need it after the launch announcement, whichever comes first.
- Local files: until you delete them.

## 7. Your rights
You can request access, rectification, erasure, restriction or portability of your data, and you can object to processing, by emailing {SUPPORT_EMAIL}. You can lodge a complaint with the Croatian data protection authority, AZOP (azop.hr), or the authority in your country.

## 8. Children
SE 27 is not directed at children under 16.

## 9. Changes
We will publish changes on this page and mention them in the release notes.

---

# SE 27 – Terms of Use (End User Licence Agreement)

*Last updated: [[DATE]]*

1. **Parties.** These terms are between you and [[LEGAL NAME]] ("we"). By installing or using SE 27 you accept them.
2. **Licence.** We grant you a personal, non-exclusive, non-transferable licence to use SE 27.
   - **Free edition:** free of charge, no time limit.
   - **Premium:** a one-time purchase (€9.99 plus VAT where applicable, no subscription) that unlocks Premium features with a licence key, on up to **3 computers** you own or control. Premium covers SE 27 for Football Manager 27 **including all of its updates**. A version for a future Football Manager edition may be a separate product.
3. **Restrictions.** You may not resell, share or publish licence keys, circumvent licence checks, or redistribute the software except by linking to our official download page.
4. **Independence.** SE 27 is an independent product. It is **not affiliated with, endorsed, sponsored or approved by Sports Interactive Ltd. or SEGA**. "Football Manager" and "FM" are their trademarks and are used only to describe compatibility. You are responsible for following the terms of Football Manager and of any online or shared career you take part in.
5. **Read-only.** SE 27 is designed only to read save files. It does not modify the game, saves or game memory.
6. **Open-source components.** SE 27 includes open-source components listed in `THIRD-PARTY-NOTICES.txt`, under their own licences, and nothing in these terms limits your rights under those licences. In particular, for the Qt / PySide6 libraries licensed under the **GNU LGPL v3**, you may replace them with modified versions and reverse-engineer them to the extent needed to debug such modifications.
7. **No guaranteed results.** SE 27 provides analysis and suggestions based on data in your save. They are opinions, not guarantees of results in the game.
8. **Updates.** We release updates to keep SE 27 working with FM27 patches and to fix defects. We make reasonable efforts but cannot guarantee compatibility with every future game patch.
9. **Warranty and liability.** We provide SE 27 with the care of a diligent developer. Your statutory consumer rights, including conformity of digital content under Directive (EU) 2019/770, are not affected. [[Lawyer: liability limitation compliant with Croatian law – no exclusion for intent or gross negligence.]]
10. **End of the Premium licence.** The Premium licence ends if the purchase is refunded or charged back, or if the key is shared in breach of section 3. The app then returns to the Free edition.
11. **Governing law.** Croatian law. Consumers keep the protection of the mandatory law of their country of residence.
12. **Contact.** {SUPPORT_EMAIL}

---

# SE 27 – Refund Policy

**30-day money-back guarantee.** If SE 27 Premium isn't right for you, email {SUPPORT_EMAIL} within **30 days** of purchase, using your purchase email. We will refund you in full through Gumroad.

- After a refund, Premium is removed: the app returns to the Free edition the next time it checks the licence online.
- Refunds go to the original payment method; the timing depends on your bank.
- This policy is in addition to your statutory rights as a consumer, including your rights for defective digital content.

> HR: U Gumroadu odaberi "30-day money back guarantee". Druga opcija, "No refunds", za EU kupce traži pravilno prikupljeno odricanje od prava na odustanak (obrazloženje u LAUNCH KIT 08).
