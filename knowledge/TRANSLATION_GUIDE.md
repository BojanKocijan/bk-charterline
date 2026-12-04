# Translation guide — a product in more than one language

**Binding for:** Law 40. **Loaded:** on demand, when work touches a project that lists more than one language in its `PROJECT_KNOWLEDGE.md`: a user-facing text, an email or message, content stored in a database, a new language, or the way a language is chosen.
**Version:** 1.0.0 (2026-12-04)

This is about the languages a **product** shows its users. The language Claude replies in is Law 1, and code, commits, PRs and docs stay in one language whatever the product shows.

> **Domain-agnostic.** These rules come from adding a second language to a working mobile web app and its API (English and Dutch, React with i18next, Postgres), and from planning a third. Examples use generic names. A project's own paths, languages and decisions live in its `PROJECT_KNOWLEDGE.md`, never here.

---

## 1. When it applies

- **More than one language listed:** everything below applies, to every PR.
- **One language:** Claude adds no translation layer, language list or language column unasked (Law 21). When the owner says a second language is coming, Claude records it in `PROJECT_KNOWLEDGE.md` and builds it when it's asked for.
- **Adding the second language** is Significant work (Law 37): intent, spec and plan first.

## 2. What `PROJECT_KNOWLEDGE.md` records

- The languages, the **base language** (every text exists in it first, and it fills any gap) and the locale used for formatting each one (for example `en-GB`, `nl-NL`).
- The **register** of each language (formal or informal, for example Dutch "je" or "u"), and product words that stay untranslated.
- **Where texts live:** interface files, long texts, email templates, server messages, database tables.
- **What stays in one language** on purpose (for example an internal admin area), and what content isn't translated yet.
- **How the language is chosen** (§5), and whether a feature flag holds a language back.

## 3. Interface texts

- **No text in a component.** Every user-facing string goes through the project's translation layer by key, grouped by area. A test fails on text left in a component; screens kept in one language on purpose go on its list of exceptions.
- **A missing translation fails the build.** Type every other language against the base language's file (or compare keys in a test), so a key added in one language and not the other can't merge.
- **Same placeholders and tags in every language.** A test checks that each translation keeps the base text's `{{placeholders}}` and markup.
- **Whole sentences, never fragments.** One string with named placeholders and the library's plural forms; word order differs between languages.
- **Resolve labels when they're shown, not when a file loads.** A label stored in a constant at import time stays in the language the app started in; read it through the translation function when rendering (a getter, or the key).
- **Long texts** (help, release notes, legal pages) are one file per language, loaded only for that language. A translated legal text says which version applies when they differ; whether a lawyer checks it is the owner's decision.
- **Error messages are texts too:** a thrown error a person can see goes through the translation layer like any label.

## 4. Languages in code

- **One list of languages per repo**, and every type, check and fallback reads it. Code never compares with a literal code (`lang === 'nl'`) and never assumes there are two.
- **API and app agree.** Each keeps the same list, and a test or a shared file keeps them equal; an unknown language falls back to the base language, never to an error.
- **Adding a language** is: its entry in the list, its texts, its content rows (§6), its emails and server messages (§7), its pages and images (§8), then the flag. The list should be the only code change.

## 5. Choosing the language

- **One order, written down** (for example: a choice not saved yet, the account, the device, the browser, the base language) and applied in one function.
- **Save the choice on the account** when the server sends anything (email, notifications), so the server knows the reader's language.
- **Public pages have an address per language** (for example `/nl/...`), with `<html lang>`, a per-language title and description, and `hreflang` links once the language is live.
- **The app tells the server its language explicitly** (a header or parameter the app sets), not through `Accept-Language`, which the browser fills in by itself.
- **A language that isn't finished** stays behind a flag; pages in it send people to the base language until it's on.

## 6. Content in a database

- **One row per language, never a column per language.** `title_nl` means a new column, and code that reads it, for every language. Store translations as rows: `(item_id, language, field, text)` or `(scope, language, key, text)`, with the base language row required.
- **The language is checked against the list**, through a `languages` table or one shared check, never a constraint that repeats the codes in every table.
- **Fallback in one place:** a view or function gives the requested language and falls back to the base language. It also says which language it gave, so the page can mark it (§8).
- **A check lists what each language is missing** (a view or query), so a content batch can't leave a gap quietly.
- **Ids never change.** Everything points at the item's id; translating touches only its text rows.
- **Copying content into a record freezes its language.** When an action copies a text into the user's own data (a plan titled after a template), decide in the spec: keep a reference so every reader sees their language, or save it in the language of the person who acted.
- **Search** covers the reader's language, and the base language too when the spec says so.
- **Content batches add every language together.** The review doc shows the languages side by side, the owner approves them, and one migration adds them (Law 35).
- **A database test adds a made-up language** and gets its rows back, with the base language for what it lacks. That proves a new language needs only rows.

## 7. Server messages, emails and sent texts

- **The API answers in the request's language.** Error messages a person can see are translated on the server, keyed by a stable code or by the base text; a test fails when a key no longer appears in the source, so a reworded message can't silently lose its translation. Messages meant only for developers stay in the base language.
- **Emails use the recipient's saved language,** not the sender's. Keep every language's copy of a template in one place and change them together.
- **Texts a person sends from the app** (a share message, an invitation they forward) use the sender's language and link to pages in it.
- **Printouts, cards and generated files** follow the language of the screen they were made from.

## 8. Formatting, layout and accessibility

- **Dates, numbers, money, lists and relative times** come from the locale (`Intl` or the library), never from strings glued together. The time zone is separate from the language.
- **Translated text is longer:** about 30% for sentences, often double for one-word labels. Check the longest language at the narrowest supported width (320 or 360 px); buttons and rows must wrap, never cut text off. Never size a control to the base language's word.
- **`<html lang>` follows the language shown.** A text in another language on the page (a fallback, a quote, a language's own name in a picker) carries its own `lang` (WCAG 3.1.2, Language of Parts).
- **Images with text** (screenshots, feature pictures) need a version per language, made by the same script.
- **Screenshots of a UI change** (Law 34, when the owner asks for them) are taken in each language the change touches, or at least the longest one.

## 9. Writing the translations

- **Claude writes them** in the register recorded for the language, and the owner, or a native speaker the owner names, approves them. Claude never presents a translation as checked by a native speaker when it wasn't.
- **Never translate what people write themselves:** their names, notes, custom content and messages show as written, in whatever language they wrote them.
- **No translation service at runtime** without the owner's decision: it sends content outside the product and can be wrong where nobody reviews it.
- **Every new text ships in every language in the same PR.** A text in the base language only is unfinished work, not a follow-up.

## 10. Checklist for a PR

- [ ] Every new or changed text exists in every listed language; the build or a test proves it.
- [ ] No text left in a component, and no literal language code in logic.
- [ ] Placeholders, plurals and markup match across languages.
- [ ] Database content added as rows per language, with the missing-translations check still empty for live languages.
- [ ] Emails, server messages and sent texts follow the right person's language.
- [ ] The longest language checked at the narrowest width.
- [ ] Demo and seeded content shows in each language too (Law 39).
