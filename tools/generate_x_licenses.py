"""Build the self-contained X 1.0 licenses and check the committed inputs offline."""

import argparse
import hashlib
import re
from pathlib import Path
from textwrap import fill


ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "original-licenses"
DEST = ROOT / "xversion-licenses"
VERSION = "1.0"
BASE_COMMIT = "3d4e86c4fc8757b11fa65d7172726f645c66c429"
# Case-insensitively sorted filenames and LF text separated by NULs at BASE_COMMIT.
BASE_DIGEST = "eda2e5a9de94143b6937becfcd6cfc0fc6ed7782b637bfe4dcc6b56009bfa808"

# Source filenames identify the correspondence even when the new name
# avoids an upstream steward's branding or implies a different legal effect.
NAMES = {
    "AFL-3.0": "Academic-Permissive-3.0-X",
    "AGPL-3.0-only": "Network-Copyleft-3.0-X",
    "Apache-2.0": "Contributor-Patent-2.0-X",
    "Artistic-2.0": "Standard-Package-2.0-X",
    "CC-BY-4.0": "Attribution-4.0-X",
    "CC-BY-SA-4.0": "Attribution-ShareAlike-4.0-X",
    "CC0-1.0": "Rights-Retained-Zero-1.0-X",
    "CECILL-2.1": "Software-Reciprocity-2.1-X",
    "CERN-OHL-P-2.0": "Hardware-Permissive-2.0-X",
    "CERN-OHL-S-2.0": "Hardware-Strong-2.0-X",
    "CERN-OHL-W-2.0": "Hardware-Weak-2.0-X",
    "EPL-1.0": "Contributor-Reciprocity-1.0-X",
    "EPL-2.0": "Contributor-Reciprocity-2.0-X",
    "EUPL-1.1": "Communication-Copyleft-1.1-X",
    "EUPL-1.2": "Communication-Copyleft-1.2-X",
    "GFDL-1.3-only": "Document-Copyleft-1.3-X",
    "GPL-2.0-only": "Software-Copyleft-2.0-X",
    "GPL-3.0-only": "Software-Copyleft-3.0-X",
    "LGPL-2.1-only": "Library-Copyleft-2.1-X",
    "LGPL-3.0-only": "Library-Copyleft-3.0-X",
    "MPL-2.0": "File-Copyleft-2.0-X",
    "OFL-1.1": "Font-Reciprocity-1.1-X",
    "OSL-3.0": "Reciprocal-Deployment-3.0-X",
    "PostgreSQL": "Database-Software-X",
    "Unlicense": "Rights-Retained-Software-X",
}

# These schedules give the full ordinary grant directly, avoiding conflicting
# dedications, named third-party licensors and template copyright fields.
MIT_GRANT = (
    "Each Licensor permits anyone obtaining a copy of the Work, free of "
    "charge, to deal in it without restriction within this grant, including "
    "use, copying, modification, merger, publication, distribution, "
    "sublicensing and sale of copies, and to permit those receiving "
    "it to do the same, subject to this License."
)
ISC_GRANT = (
    "Permission to use, copy, modify and distribute the Work for any "
    "purpose with or without fee is granted subject to this License."
)
NO_NOTICE = (
    "No attribution or license notice is required for ordinary "
    "redistribution. X section 10 still limits every downstream grant "
    "and governs processors in a specific-risk arrangement."
)
MIT_DISCLAIMER = (
    'THE WORK IS PROVIDED "AS IS", WITHOUT EXPRESS OR IMPLIED WARRANTIES, '
    "INCLUDING MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND "
    "NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS "
    "BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY IN CONTRACT, TORT "
    "OR OTHERWISE ARISING FROM, OUT OF OR IN CONNECTION WITH THE WORK, "
    "ITS USE OR OTHER DEALINGS IN IT."
)
ISC_DISCLAIMER = (
    'THE WORK IS PROVIDED "AS IS". THE AUTHOR DISCLAIMS ALL WARRANTIES, '
    "INCLUDING IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS. THE "
    "AUTHOR SHALL NOT BE LIABLE FOR SPECIAL, DIRECT, INDIRECT OR "
    "CONSEQUENTIAL DAMAGES OR DAMAGES FROM LOSS OF USE, DATA OR PROFITS "
    "IN CONTRACT, NEGLIGENCE OR OTHER TORT ARISING OUT OF OR IN CONNECTION "
    "WITH THE USE OR PERFORMANCE OF THE WORK."
)

DIRECT = {
    "MIT": (
        MIT_GRANT,
        "Include the Work's copyright notice and this complete permission "
        "notice in all copies or substantial portions of the Work.",
        MIT_DISCLAIMER,
    ),
    "MIT-0": (MIT_GRANT, NO_NOTICE, MIT_DISCLAIMER),
    "0BSD": (ISC_GRANT, NO_NOTICE, ISC_DISCLAIMER),
    "ISC": (
        ISC_GRANT,
        "Include the copyright notice of the Work and this permission "
        "notice in all copies.",
        ISC_DISCLAIMER,
    ),
    "Unlicense": (
        "Each Licensor retains copyright and grants every Eligible Recipient "
        "a worldwide, royalty-free, nonexclusive license for its full term "
        "to copy, modify, publish, use, compile, sell and distribute the Work "
        "by any means in source or binary form for commercial and other "
        "purposes under this License. No public-domain dedication, "
        "abandonment or unconditional release takes effect here.",
        NO_NOTICE,
        MIT_DISCLAIMER,
    ),
    "CC0-1.0": (
        "Each Licensor retains its rights and grants each Eligible Recipient "
        "a direct, worldwide, royalty-free, nonexclusive, nontransferable "
        "and nonsublicensable license for the full term of the rights to "
        "reproduce, adapt, display, perform, communicate, distribute, "
        "extract, reuse and otherwise exploit the Work in all media for "
        "any purpose under this License. This covers the Licensor's "
        "licensable copyright, related rights, database rights and similar "
        "rights, including licensable moral, publicity, privacy and unfair "
        "competition rights in the Work to the extent licensable. Each "
        "eligible subsequent recipient receives the same offer.",
        "The Licensor makes no public-domain dedication, waiver, general "
        "non-assertion or public fallback grant. Patent and trademark "
        "rights are reserved.",
        NO_NOTICE,
        'THE WORK IS OFFERED "AS IS" WITHOUT ANY REPRESENTATION OR WARRANTY, '
        "EXPRESS, IMPLIED OR STATUTORY, INCLUDING TITLE, MERCHANTABILITY, "
        "FITNESS, NONINFRINGEMENT, ACCURACY OR ABSENCE OF ERRORS OR DEFECTS. "
        "THE LICENSOR ASSUMES NO RESPONSIBILITY FOR CLEARING THIRD-PARTY "
        "RIGHTS OR OBTAINING CONSENTS.",
    ),
    "PostgreSQL": (
        "Each Licensor permits use, copying, modification and distribution "
        "of the Work and its documentation for any purpose without fee or "
        "a separate written agreement. Include the Work's copyright notice "
        "and this License, including the following limitations, in all copies.",
        "THE LICENSOR SHALL NOT BE LIABLE FOR DIRECT, INDIRECT, SPECIAL, "
        "INCIDENTAL OR CONSEQUENTIAL DAMAGES, INCLUDING LOST PROFITS, "
        "ARISING FROM USE OF THE WORK AND ITS DOCUMENTATION EVEN WHEN "
        "ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.",
        'THE WORK IS PROVIDED "AS IS". THE LICENSOR DISCLAIMS ALL '
        "WARRANTIES INCLUDING MERCHANTABILITY AND FITNESS FOR A PARTICULAR "
        "PURPOSE AND HAS NO DUTY TO PROVIDE SUPPORT, MAINTENANCE, UPDATES, "
        "ENHANCEMENTS OR MODIFICATIONS.",
    ),
}

# Each reference is reproduced separately in the same file. The schedule
# specifies how those provisions operate under this independent grant.
INCORPORATION = """All operative terms of the reference document at the end of this file
apply as Base Rules subject to X sections 1–19 and the adjustments in
this schedule.
For that purpose, references to the governing license or agreement mean
this X edition, and references to the licensed subject and rights holders
mean their counterparts under X section 1. Read any public grant, waiver,
source offer, automatic extension, unrestricted operation or right to
pass on permissions subject to X sections 3–10. Verification, incident
obligations and special termination are governed by X sections 11–18.

The reference's document authorship, amendments, publishing authority,
sample notices and instructions do not govern this X text or offer
the Work under a second license. Read project-specific fields using
the actual project notice. Reproduce any required permission text by
including this whole file. Internal references within the reference
document retain their original numbering. The reference alone does not
identify its authors or stewards as Licensors of the Work."""

GNU3 = (
    "For purposes of this offer, Base sections 2, 7 and 10 confer no "
    "power to delete or override any X provision as a further restriction "
    "or additional term. The ordinary limits on additional terms continue "
    "for other restrictions. Sections 6, 10 and 11 limit written offers, "
    "automatic grants and contributor patent extensions to Eligible "
    "Recipients. Base section 8 governs ordinary violations. No election "
    "of another version under Base section 14 applies."
)
ROSEN = (
    "Use the exact X name and version adjacent to the copyright notice "
    "for adoption. Sections 1–3, 5–7 and 9 of the Base govern the copyright "
    "and patent grants, source access, External Deployment, attribution, "
    "provenance warranty and reasonable efforts to obtain express assent. "
    "Base section 16 pertains to the reference document."
)

VARIANTS = {
    "AFL-3.0": ROSEN + (
        " Base section 1(c) allows other compatible distribution terms "
        "subject to continuing X conditions on Covered Material."
    ),
    "AGPL-3.0-only": GNU3 + (
        " Base sections 4–6 preserve whole-work copyleft, Corresponding "
        "Source and required Installation Information. Under Base section "
        "13 a modified version supporting remote interaction must prominently "
        "offer its Corresponding Source to all eligible remote users free "
        "of charge across the network. The special permission to combine "
        "with a standard GPLv3 work and the related source extension do "
        "not apply under this offer."
    ),
    "Apache-2.0": (
        "The contributor copyright and patent grants and patent-litigation "
        "termination in Base sections 2 and 3 apply. Keep all required "
        "change notices, attributions and applicable NOTICE content under "
        "section 4. Other terms on additions or a derivative as a whole "
        "must preserve this grant for Covered Material. Under section 5 "
        "intended contributions use this X edition unless expressly "
        "designated otherwise or governed by a separate agreement."
    ),
    "Artistic-2.0": (
        "Standard and Modified Versions retain their different source "
        "and compiled distribution paths. The Original License of this "
        "Work is this X edition. Under Base sections 4–6 an alternative "
        "source offer must preserve section 10 of the X terms. Base "
        "sections 7–9 continue to govern aggregation, embedding, linking "
        "and independent extensions. Base section 13 governs patents."
    ),
    "BlueOak-1.0.0": (
        "The copyright and patent permissions apply to the extent of "
        "each contributor's grant. Give the full X text or a link to "
        "that exact edition under Notices. For an ordinary notice failure "
        "the Excuse provision preserves the license if You take all "
        "practical steps to comply within 30 days after written notice. "
        "That remedy applies even if the omitted notice was this X text."
    ),
    "BSD-2-Clause": (
        "For source redistribution keep the actual copyright notice, "
        "conditions and disclaimer. For binary redistribution reproduce "
        "them in the documentation or other accompanying materials."
    ),
    "BSD-2-Clause-Patent": (
        "Both redistribution conditions apply. The express patent grant "
        "covers only necessary claims for contributions alone and the "
        "specified original combination at the time of contribution. "
        "It supplies no license for other combinations."
    ),
    "BSD-3-Clause": (
        "Keep the required source notices and reproduce them for binaries. "
        "The prohibition on endorsement and promotion without prior "
        "written permission protects the actual holder and contributors."
    ),
    "BSD-3-Clause-Clear": (
        "Retain both source and binary notice conditions, the prohibition "
        "on unauthorized endorsement and the explicit exclusion of both "
        "express and implied patent licenses."
    ),
    "BSD-4-Clause": (
        "Keep source and binary notices and the non-endorsement rule. "
        "Use the advertising acknowledgment required by Base condition 3 "
        "with the organization identified in the Work's actual notice. "
        "Preserve any acknowledgment already required for third-party code."
    ),
    "BSL-1.0": (
        "The Base exception for copies or derivatives solely in the form "
        "of machine-executable object code generated by a source language "
        "processor exempts those copies from the ordinary notice duty "
        "in X section 10 as well. Apply the full notice rule to other copies."
    ),
    "CC-BY-4.0": (
        "Retain attribution, indication of changes, removal of requested "
        "credit where practicable, and the database provisions. Base "
        "section 2(a)(5) extends the same X offer to eligible recipients "
        "and bars additional recipient restrictions within that grant. "
        "The duration, automatic cure and express reinstatement rules "
        "of Base section 6 apply to ordinary violations."
    ),
    "CC-BY-SA-4.0": (
        "Retain attribution, marking of modifications and database rights. "
        "Under Base sections 2(a)(5) and 3(b) eligible recipients receive "
        "the same offer. When sharing Adapted Material, license Your "
        "contributions to it under this same X edition. Neither the "
        "compatible-license list nor later-version options replace it. "
        "Base section 6 governs ordinary violations and reinstatement."
    ),
    "CECILL-2.1": (
        "Retain Base articles 3–5 on acceptance, use, distribution, "
        "access to source, documentation and notices. The scope for "
        "separate External Modules is preserved. The routes to other "
        "licenses in article 5.3.4 and to later versions in article 12 "
        "are unavailable for Covered Material. Articles 8–10 and 13 "
        "continue for liability, warranty, ordinary termination and disputes."
    ),
    "CERN-OHL-P-2.0": (
        "Base sections 2–4 preserve direct licensing, source notices "
        "and permissive making and conveyance of Products. Section 3.4 "
        "permits different terms only within X section 10. Making or "
        "conveying a Product alone creates no new reciprocal source duty. "
        "Base sections 6 and 7 govern patents and ordinary termination."
    ),
    "CERN-OHL-S-2.0": (
        "Apply strong reciprocity to modified Covered Source as a whole, "
        "subject to the Available Component provisions. Preserve Complete "
        "Source, Source Location and Product obligations in Base sections "
        "3 and 4. Section 5 contracting requires an eligible route. "
        "Base sections 7 and 8 govern patents and ordinary termination. "
        "Compatibility and version rules supply no alternative X grant."
    ),
    "CERN-OHL-W-2.0": (
        "Keep weak reciprocity, the exclusions for Available Components "
        "and External Material, and the applicable Complete Source and "
        "Source Location duties. Base section 4.3 permits different "
        "Product terms subject to X section 10. Contracting under Base "
        "section 5 requires an eligible route. Base sections 7 and 8 "
        "govern patents and ordinary termination."
    ),
    "ECL-2.0": (
        "Use the specific contributor patent grant in Base section 3, "
        "including its employment limitation and litigation trigger. "
        "Apply sections 4–6 on changes, attribution, NOTICE, contributions "
        "and trademarks. The normal contribution default refers to this "
        "edition and respects any separate contribution agreement."
    ),
    "EPL-1.0": (
        "Preserve the distinction between the Program, Contributions "
        "and separate modules. Apply Base sections 2–4 on contributor "
        "patents, source availability, different object-code terms and "
        "commercial indemnity. Base section 7 governs ordinary cure and "
        "patent termination. The steward cannot update this X edition."
    ),
    "EPL-2.0": (
        "Retain the definitions of Modified Works and Contributions, "
        "source availability, patent and commercial distribution duties. "
        "Base section 3.1(b) permits different distribution terms only "
        "within this grant. The Secondary License option in section "
        "3.2(a) and Exhibit A is disabled. Base section 7 governs "
        "ordinary cure and patent termination."
    ),
    "EUPL-1.1": (
        "Distribution and Communication trigger the Base source and "
        "copyleft conditions. In article 5 the compatible-license "
        "override and later-version option do not operate for Covered "
        "Material. Preserve the chain of authorship, notices, applicable "
        "law, jurisdiction and ordinary termination provisions."
    ),
    "EUPL-1.2": (
        "Preserve Distribution or Communication, network access to "
        "essential functionality, source availability, change notices "
        "and copyleft under Base articles 1–6. Article 5's compatibility "
        "override and articles 5 and 13's version options are disabled. "
        "Retain articles 12, 14 and 15 for ordinary termination and disputes."
    ),
    "GFDL-1.3-only": (
        "Preserve the Document, Modified Version, Transparent copy, "
        "Invariant Section and Cover Text provisions, including rules for "
        "quantity, translation and aggregation. Identify applicable "
        "sections and texts in the project notice. The Base restrictions "
        "on extra conditions govern additions to this grant. Apply Base "
        "section 9 to ordinary breaches. Sections 10 and 11 offer no "
        "version switch or relicensing route."
    ),
    "GPL-2.0-only": (
        "Preserve Base sections 1–3 on source copies, whole-work licensing "
        "and object distribution, including all applicable source options. "
        "Written offers and the automatic grant under section 6 reach "
        "Eligible Recipients only. Base section 4 governs ordinary "
        "breaches. Sections 6 and 9 confer no power to remove X conditions "
        "or choose another version."
    ),
    "GPL-3.0-only": GNU3 + (
        " Base sections 4–6 retain whole-work conveyance, Corresponding "
        "Source and applicable Installation Information. Base section 13 "
        "supplies no special permission here to combine with standard "
        "network copyleft code under incompatible terms."
    ),
    "LGPL-2.1-only": (
        "Preserve the distinction between the Library and a work using it. "
        "Base sections 4–7 retain source access, relinking, modification "
        "and reverse engineering for debugging such changes. Base section "
        "8 governs ordinary breaches. Sections 3, 10 and 13 grant no "
        "standard GPL switch, removal of X conditions or version election."
    ),
    "LGPL-3.0-only": GNU3 + (
        " Those Base references address the embedded general terms. "
        "The library supplement governs its exceptions, headers, combined "
        "works, relinking, debugging and combined libraries under its "
        "sections 1–5. The supplement's section 2(b) allows the general "
        "terms without library permissions only with all X terms intact. "
        "Its section 6 and general section 13 confer no unrestricted "
        "version or combination route. This file contains both texts."
    ),
    "LPPL-1.3c": (
        "Identify the components, maintenance status and Current Maintainer "
        "under the Base rules. Retain modification identification, "
        "availability of original copies, Compiled Work conditions and "
        "the maintenance succession procedure. No ordinary maintenance "
        "change or exemption renounces X conditions. Running remains "
        "unrestricted within the eligible scope."
    ),
    "MPL-2.0": (
        "Keep the file scope of Covered Software, contributor patent terms, "
        "Executable and Source Code Form duties, and Larger Work treatment. "
        "Under Base sections 3.3 and 10, no Secondary License or later "
        "version is offered here. Use the actual X notice in place of "
        "the specimen exhibits for this Work. Base section 5 applies "
        "to ordinary termination and reinstatement."
    ),
    "MS-PL": (
        "Preserve the copyright and patent grants, including patent "
        "termination under Base section 3(B). Base section 3(D) requires "
        "source under this edition and permits compliant compiled terms."
    ),
    "MS-RL": (
        "Base section 3(A) requires source for each covered file, with "
        "separate files treated as stated there. Apply sections 3(C)–(E) "
        "on patent termination, notices and compliant source and object "
        "distribution."
    ),
    "MulanPSL-2.0": (
        "Apply Base sections 1–5 on copyright, patent grants and termination, "
        "trademarks, distribution notices and disclaimers. Base section 6 "
        "gives Chinese priority over English within the bilingual reference "
        "document only. The independent X provisions and this schedule "
        "are issued in English and control the scope of this offer."
    ),
    "NCSA": (
        "Use the actual development group, institution and URL identified "
        "for the Work in its copyright notice. Retain that notice, source "
        "and binary conditions, disclaimer and restrictions on endorsement "
        "by those parties or the contributors."
    ),
    "ODbL-1.0": (
        "Distinguish the Database, individual Contents, Derivative Database, "
        "Collective Database and Produced Work. Keep database rights, "
        "notices, ShareAlike and access duties under Base sections 2–4. "
        "A compatible license, proxy or later-version election under 4.4 "
        "cannot replace this grant. Sections 4.7 and 4.8 protect the "
        "eligible grant and prohibit sublicensing. Section 5 waivers "
        "apply only within the grant. Sections 6 and 9 preserve statutory "
        "rights and govern ordinary breaches respectively."
    ),
    "OFL-1.1": (
        "Apply all five font conditions, including the prohibition on "
        "standalone sale, bundling and notice rules, Reserved Font Names "
        "and endorsement limits. Documents created with a font remain "
        "outside the font licensing requirement. Any processing of the "
        "covered font itself through an Excluded System remains prohibited."
    ),
    "OSL-3.0": ROSEN + (
        " Section 1(c) of the Base requires distribution of Original "
        "and Derivative Works under this same X edition, including on "
        "External Deployment as defined in Base section 5."
    ),
    "UPL-1.0": (
        "Keep the express copyright and patent grants, including Larger "
        "Works identified in lrgrwrks.txt when supplied. The option of "
        "other sublicense terms operates within X section 10. A permitted "
        "short reference must identify this X edition and the actual "
        "copyright notice accompanies it."
    ),
    "Vim": (
        "Apply Base parts I–IV to the designated Work and its maintainer "
        "as identified in the project notice. Substitute the corresponding "
        "version display and startup screen of the Work where applicable. "
        "Keep applicable contact and source duties. Part II.2(e), the "
        "later-version route and the option for previous Vim releases "
        "supply no license switch for this Work."
    ),
    "WTFPL": (
        "The broad permission covers all acts under Licensor-controlled "
        "copyright subject to this X edition. No patent, trademark, "
        "unconditional waiver or dedication is granted. No ordinary "
        "distribution notice is required."
    ),
    "Zlib": (
        "Preserve truthful identification of origin, clear marking of "
        "altered source and retention of notices in source distributions. "
        "Acknowledgment in product documentation remains optional. "
        "Binary distribution alone adds no ordinary notice requirement."
    ),
}

def name_for(base_id):
    return NAMES.get(base_id, f"{base_id}-X")


def identifier(base_id):
    return f"LicenseRef-{name_for(base_id)}-{VERSION}"


def read_bases():
    texts = {}
    checksum = hashlib.sha256()
    for path in sorted(BASE.glob("*.txt"), key=lambda item: item.name.casefold()):
        content = path.read_bytes().replace(b"\r\n", b"\n")
        checksum.update(path.name.encode() + b"\0" + content + b"\0")
        texts[path.stem] = content

    if checksum.hexdigest() != BASE_DIGEST:
        raise ValueError(f"Original text set differs from {BASE_COMMIT}")
    if DIRECT.keys() & VARIANTS.keys() or texts.keys() != DIRECT.keys() | VARIANTS.keys():
        raise ValueError("Every original must have exactly one X schedule")
    if NAMES.keys() - texts.keys():
        raise ValueError("Unexpected base name")
    if len({identifier(key).casefold() for key in texts}) != len(texts):
        raise ValueError("Duplicate X identifier")
    return texts


def license_text(base_id, original, terms):
    heading = (
        f"{name_for(base_id)}\nVersion {VERSION}\n"
        f"SPDX-License-Identifier: {identifier(base_id)}\n"
        "X license text by xiaLingLuo\n"
    )
    source = (
        f"This custom license differs from {base_id}.\n"
        f"Source SHA-256 (LF): {hashlib.sha256(original).hexdigest()}\n"
        f"https://github.com/xiaLingLuo/NoCLAUDELicenses/blob/{BASE_COMMIT}/original-licenses/{base_id}.txt\n"
    )
    if base_id in DIRECT:
        schedule = "\n\n".join(fill(p, 73) for p in DIRECT[base_id])
        appendix = ""
    else:
        schedule = INCORPORATION + "\n\n" + fill(VARIANTS[base_id], 73)
        # Preserve the source wording, including examples and original notices.
        reference = "\n".join(line.rstrip(" \t") for line in original.decode().split("\n"))
        appendix = (
            "\nREFERENCE DOCUMENT FOR SCHEDULE A\n"
            "The following text supplies the incorporated Base Rules only.\n"
            "It makes no separate offer for the Work. The source digest above\n"
            "identifies the original before removal of trailing spaces.\n\n"
            + reference
        )

    return (
        heading + "\n" + terms + "\n\n"
        "SCHEDULE A — ORDINARY GRANT AND CONDITIONS\n\n"
        + schedule + "\n\n" + source + appendix
    )


def catalog(base_ids):
    intro = """# X licenses 1.0

Each row pairs a standard reference with a custom license. The X file is
self-contained. Its name ends in `-X` and its file in `-x.txt`.

## Adopt one license

1. Choose an X file in the middle column. Copy its **entire contents** to
   `LICENSE` in your project. Include the reference document when present
   in that file. Do not offer the standard license as an alternative for the
   same material if you intend the exclusion to apply.
2. Put a notice next to your copyright statement or in your project README.
   Identify the covered paths, exclusions, rights holders and a monitored
   private contact. Use the exact name and identifier from the same row.
   Call attention to the restrictions before accepting contributions or
   arranging processing. Obtain express assent where required.
3. Keep the notices for all outside components. Supply project-specific
   items required by Schedule A, such as source offers, change notices,
   NOTICE attributions, font names, document cover texts, hardware source
   locations or maintainer details. Verify the rights of all contributors
   and any separate grants required by your hosting platform.

Example for a project whose owner chooses MIT-X, with fields to replace

```text
Copyright (c) <year> <rights holder>
Scope: <project and covered paths>, except <separately licensed material>
Licensed under MIT-X 1.0. The complete terms are in LICENSE.
SPDX-License-Identifier: LicenseRef-MIT-X-1.0
No Anthropic or Claude use, including downstream systems at any depth.
Check AI routes before use. Submission to an excluded destination
terminates the affected grant immediately.
See sections 11–16 for verification, reporting and termination duties.
Private incident contact: <monitored email address>
```

## How the terms work

The X grant excludes Anthropic, its covered successors and agents, Claude
and every generation of technical descendants. The exclusion follows
covered material through redistributions, transformations and processing.
An independent project, a shared standard or similar output alone does
not establish model ancestry. Unrelated use retains the ordinary terms
of the chosen variant. Ordinary errors follow its own remedy rules.

| Situation | Applicable rule |
| --- | --- |
| Excluded applicant | Ineligible from the outset, including through proxies (§§3–6) |
| Ordinary use without a specific risk | Base Rules, no special audit or processing log (§11) |
| Ordinary missing credit or notice | Base conditions and any original cure process (§15) |
| AI route or specific exclusion risk | Verify first, suspend an uncertain route, check changes (§§10–12) |
| Submission to an excluded destination, even unintended | Immediate termination for the affected Work (§15) |
| Deliberate evasion or knowing facilitation | Independent serious breach even if unsuccessful (§15) |
| Intentional concealment, obstruction or evidence destruction | Independent serious breach (§§13, 15) |

For a specific risk, verify the route, obtain binding commitments from
the relevant recipient before access and keep a minimal lawful record.
Verified isolated processing without that risk needs no special log.

On a credible incident, stop affected processing and preserve lawful
evidence immediately. Notify privately within 24 hours, give a preliminary
report and notify affected handlers within 72 hours, report findings within
14 days and document disposition within 30 days. Update every 30 days
until resolved. Sections 12–17 cover legal limits, lawful alternatives,
control changes, independent downstream rights and continuing duties.

These are custom, source-available terms. Only a person with authority
over the relevant rights can adopt them. Earlier grants and mandatory
exceptions can still apply. The retained-rights variants corresponding to
CC0 and the Unlicense grant permissions while retaining copyright.
The published X text governs. The short notices and README translations
are guidance. [Optional notices and web controls](../templates/README.md)
support deployment on infrastructure you control.

## Catalog

| Original reference | X license 1.0 | Custom identifier |
| --- | --- | --- |"""
    rows = [intro]
    for key in sorted(base_ids, key=str.casefold):
        rows.append(
            f"| [{key}](../original-licenses/{key}.txt) "
            f"| [{name_for(key)}]({key}-x.txt) | `{identifier(key)}` |"
        )
    return "\n".join(rows) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="check outputs without writing")
    args = parser.parse_args()
    bases = read_bases()
    terms = Path(__file__).with_name("x_terms.txt").read_text(encoding="utf-8").strip()
    expected = [str(i) for i in range(20)]
    if re.findall(r"^(\d+)\. ", terms, re.MULTILINE) != expected:
        raise ValueError("Missing, duplicate or misordered X section")

    outputs = {
        DEST / f"{key}-x.txt": license_text(key, data, terms)
        for key, data in bases.items()
    }
    outputs[DEST / "README.md"] = catalog(bases)
    extra = set(DEST.glob("*.txt")) - outputs.keys()
    if extra:
        raise ValueError(f"Unexpected license files: {sorted(extra)}")

    if args.check:
        for path, text in outputs.items():
            if not path.is_file() or path.read_text(encoding="utf-8") != text:
                raise SystemExit(f"Missing or stale output: {path.relative_to(ROOT)}")
    else:
        DEST.mkdir(exist_ok=True)
        for path, text in outputs.items():
            path.write_bytes(text.encode("utf-8"))

    print(f"{'Verified' if args.check else 'Generated'} {len(bases)} X licenses, version {VERSION}")


if __name__ == "__main__":
    main()
