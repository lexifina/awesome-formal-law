# Awesome Formal Law [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

Projects that formalise law (constitutions, statutes, regulations, by-laws) so that a machine can check it, and a draft of shared standards for that work.

This index lets these projects find each other, compare methods and agree on common ways to report what they find and how sure they are. That way each project's findings can be checked against the others'.

[Standards (draft)](STANDARDS.md) · [Add a project](CONTRIBUTING.md) · [All entries as JSON](registry.json)

## Contents

- [Formalisations by jurisdiction](#formalisations-by-jurisdiction)
  - [Multi-jurisdiction](#multi-jurisdiction)
  - [Americas](#americas)
  - [Europe](#europe)
  - [Asia and Pacific](#asia-and-pacific)
- [Frameworks and templates](#frameworks-and-templates)
- [Tools](#tools)
- [Other languages and engines](#other-languages-and-engines)
- [Other lists](#other-lists)
- [Notes](#notes)

## Formalisations by jurisdiction

Lean 4 unless another method is named in brackets.

<!-- list:start -->
165 projects. 101 of them formalise the law of 32 countries and the EU, with their states and cities, or of many places at once. Licences and stars as GitHub or GitLab report them on 2026-12-09.

### Multi-jurisdiction

| Where            | Project                                                                 | Covers                                                                                                            | Licence  | ★    |
| ---------------- | ----------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- | -------- | ---- |
| 202 tax systems  | [lexifina/lean-tax-models](https://github.com/lexifina/lean-tax-models) | Tax systems of 202 countries and territories, with a shared kernel                                                | CC0-1.0  | 12   |
| Many countries   | [lexifina/global-law](https://github.com/lexifina/global-law)           | Law of many countries as Git histories, one repository per jurisdiction or court, with Lean proofs and tax models | see repo | 2485 |
| Many tax systems | [lexifina/tax-code-search](https://github.com/lexifina/tax-code-search) | Drafting faults in tax law, with the laws searched and every finding                                              | CC0-1.0  | 0    |

### Americas

| Where                        | Project                                                                                                                 | Covers                                                                                                   | Licence      | ★   |
| ---------------------------- | ----------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- | ------------ | --- |
| United States                | [lexifina/lean-us-law](https://github.com/lexifina/lean-us-law)                                                         | Federal and state law in force: Constitution, US Code, CFR, uncodified statutes; typed and proved faults | CC0-1.0      | 283 |
| United States                | [Trinkle23897/lean-us-ca-tax](https://github.com/Trinkle23897/lean-us-ca-tax)                                           | Federal and California tax, 2025                                                                         | CC0-1.0      | 2   |
| United States                | [nlaanait/us-tax-lean](https://github.com/nlaanait/us-tax-lean)                                                         | Federal tax law: IRC §351 and Title 26                                                                   | see repo     | 1   |
| United States                | [peyton-thalman/retirement-tax-proofs](https://github.com/peyton-thalman/retirement-tax-proofs)                         | Where the 2026 federal marginal rate on retirees spikes                                                  | Apache-2.0   | 0   |
| United States                | [craneq-io/engine](https://github.com/craneq-io/engine)                                                                 | Tax rules with cited provisions, from 26 USC §7703(a)                                                    | not detected | 0   |
| United States                | [bryanquocle/food-law-lean](https://github.com/bryanquocle/food-law-lean)                                               | 21 CFR Parts 113, 114 and 117 (food safety), executable                                                  | MIT          | 0   |
| United States                | [platonicsocrates/lean-us-tax-code](https://github.com/platonicsocrates/lean-us-tax-code)                               | Internal Revenue Code and federal tax regulations: structure and 97,020 citations checked                | not detected | 0   |
| United States: San Francisco | [CyrusNuevoDia/lean-san-francisco-law](https://github.com/CyrusNuevoDia/lean-san-francisco-law)                         | Municipal code sources and citations                                                                     | not detected | 0   |
| Canada                       | [richardsondx/lean-canadian-law](https://github.com/richardsondx/lean-canadian-law)                                     | Every federal Act and regulation, English and French; cross-references checked                           | see repo     | 213 |
| Canada                       | [compiled-ai-labs/tax-rules-compiler](https://github.com/compiled-ai-labs/tax-rules-compiler)                           | Federal income-tax withholding, pinned to the text of the Income Tax Act (OpenFisca)                     | Apache-2.0   | 1   |
| Canada                       | [Fink692/Lean-Law](https://github.com/Fink692/Lean-Law)                                                                 | Federal law: structure and legislative linting                                                           | not detected | 0   |
| Canada                       | [derekblair/canadian-law-lean](https://github.com/derekblair/canadian-law-lean)                                         | Constitution Acts 1867 and 1982, with the Charter                                                        | not detected | 0   |
| Canada: Alberta              | [richardsondx/lean-alberta-law](https://github.com/richardsondx/lean-alberta-law)                                       | Every consolidated Act and regulation                                                                    | see repo     | 1   |
| Canada: Halifax              | [meetr1912/lean-halifax-law](https://github.com/meetr1912/lean-halifax-law)                                             | By-law catalogue and charter                                                                             | MIT          | 0   |
| Canada: London, Ontario      | [oldsnakenewtrik/lean-london-ont-law](https://github.com/oldsnakenewtrik/lean-london-ont-law)                           | Municipal by-laws and regulations; cross-references checked                                              | MIT          | 0   |
| Canada: Montréal             | [hristovassilev/lean-montreal-law](https://github.com/hristovassilev/lean-montreal-law)                                 | The city's by-law catalogue, with proofs for selected by-laws                                            | MIT          | 7   |
| Canada: Ontario              | [richardsondx/lean-ontario-law](https://github.com/richardsondx/lean-ontario-law)                                       | Every consolidated statute and regulation                                                                | see repo     | 11  |
| Canada: Ontario              | [jaxson/lean-on-law](https://github.com/jaxson/lean-on-law)                                                             | Citation audit of statutes and regulations, re-checked in Lean                                           | MIT          | 0   |
| Canada: Quebec               | [andrewkoumoudjian/lean-qc-law](https://github.com/andrewkoumoudjian/lean-qc-law)                                       | Statutes and regulations, French compared with English; a Catala tax model                               | not detected | 10  |
| Canada: Toronto              | [CyrusNuevoDia/lean-toronto-law](https://github.com/CyrusNuevoDia/lean-toronto-law)                                     | Municipal code sources and citations                                                                     | not detected | 0   |
| Mexico                       | [CoyStan/lean-mexican-law](https://github.com/CoyStan/lean-mexican-law)                                                 | Structure and citations of federal law (in progress)                                                     | not detected | 5   |
| El Salvador                  | [nicolasburtey/el-salvador-laws](https://github.com/nicolasburtey/el-salvador-laws)                                     | All legislation in force; banking and financial law in depth                                             | not detected | 0   |
| El Salvador                  | [jnmarti/lean-tax-sv](https://github.com/jnmarti/lean-tax-sv)                                                           | Tax Code (Decreto Legislativo 230)                                                                       | not detected | 0   |
| Brazil                       | [renoirvieir4/lean-brazilian-civil-code](https://github.com/renoirvieir4/lean-brazilian-civil-code)                     | Civil Code (Lei 10.406/2002)                                                                             | see repo     | 80  |
| Brazil                       | [renoirvieir4/lean-brazilian-criminal-code](https://github.com/renoirvieir4/lean-brazilian-criminal-code)               | Criminal Code, with financial and money-laundering laws                                                  | see repo     | 16  |
| Brazil                       | [simiao-cavalcante/erros-logicos-cf88](https://github.com/simiao-cavalcante/erros-logicos-cf88)                         | Drafting and logic faults in the 1988 Constitution and ADCT                                              | MIT          | 2   |
| Brazil                       | [franklinbaldo/leandro](https://github.com/franklinbaldo/leandro)                                                       | Brazilian law (LeanDRO)                                                                                  | MIT          | 2   |
| Brazil                       | [brenorb/leis-formais](https://github.com/brenorb/leis-formais)                                                         | Constitution and federal law, with traceable sources                                                     | see repo     | 1   |
| Brazil                       | [renoirvieir4/lean-brazilian-federal-constitution](https://github.com/renoirvieir4/lean-brazilian-federal-constitution) | 1988 Constitution, ADCT and all amendments                                                               | see repo     | 1   |
| Brazil                       | [lexifina/lean-brazil-law](https://github.com/lexifina/lean-brazil-law)                                                 | Federal law in force                                                                                     | CC0-1.0      | 0   |
| Brazil                       | [bruno-lambreht/lean-br-law](https://github.com/bruno-lambreht/lean-br-law)                                             | 208 federal, state and municipal laws; a linter for bills in the Chamber                                 | see repo     | 0   |
| Brazil                       | [themrzmaster/compilalei](https://github.com/themrzmaster/compilalei)                                                   | Federal laws and decrees                                                                                 | MIT          | 0   |
| Brazil                       | [gdavidss/direito-em-lean](https://github.com/gdavidss/direito-em-lean)                                                 | Federal drafting faults; the 2026 income tax reform                                                      | see repo     | 0   |
| Brazil                       | [VictorGSchneider/lean-lei-br](https://github.com/VictorGSchneider/lean-lei-br)                                         | Federal law, starting with the 1988 Constitution                                                         | CC0-1.0      | 0   |
| Brazil                       | [kalbornoz-vibe/br-tax-lean](https://github.com/kalbornoz-vibe/br-tax-lean)                                             | The tax reform: LC 214/2025 and Decreto 12.955/2026                                                      | MIT          | 0   |
| Chile                        | [elcomparemaquito/ley-chilena-lean](https://github.com/elcomparemaquito/ley-chilena-lean)                               | Chilean legislation, with some Catala                                                                    | MIT          | 0   |
| Argentina                    | [augusto-rehfeldt/ar-law-proofs](https://github.com/augusto-rehfeldt/ar-law-proofs)                                     | National tax law                                                                                         | not detected | 1   |

### Europe

| Where                 | Project                                                                                                                     | Covers                                                                                                             | Licence      | ★   |
| --------------------- | --------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------ | ------------ | --- |
| European Union        | [lexifina/lean-eu-law](https://github.com/lexifina/lean-eu-law)                                                             | EU Treaties, Charter and acts; French and German law in force                                                      | CC0-1.0      | 0   |
| European Union        | [MaCeeeee/konflikt-lesarten](https://github.com/MaCeeeee/konflikt-lesarten)                                                 | AI Act art. 26(6) against GDPR art. 17(1)                                                                          | MIT          | 0   |
| United Kingdom        | [alecgard/uk-law-as-lean](https://github.com/alecgard/uk-law-as-lean)                                                       | Social security Acts and the Universal Credit Regulations                                                          | not detected | 0   |
| United Kingdom        | [devitltduk/uk-tax-lean](https://github.com/devitltduk/uk-tax-lean)                                                         | Tax and benefits for one household, 2026-27                                                                        | not detected | 0   |
| United Kingdom        | [James-AdaptIntel/uk-proved-rules](https://github.com/James-AdaptIntel/uk-proved-rules)                                     | UK rules as small programs with proofs (Bend)                                                                      | MIT          | 0   |
| United Kingdom: Wales | [PrinceOfWales-1/welsh-law-lean](https://github.com/PrinceOfWales-1/welsh-law-lean)                                         | Acts and Measures of the Senedd                                                                                    | MIT          | 0   |
| France                | [benfavre/impots-lean](https://github.com/benfavre/impots-lean)                                                             | Tax law                                                                                                            | MIT          | 1   |
| France                | [s5gw2wc849-lang/cotisations-sociales-et-patronales](https://github.com/s5gw2wc849-lang/cotisations-sociales-et-patronales) | Employee and employer social contributions, 2026                                                                   | not detected | 1   |
| France                | [lulgabc/codes-fr](https://github.com/lulgabc/codes-fr)                                                                     | The codified corpus (LEGI); Code du travail entitlements (Datalog, Prolog, Lean 4)                                 | see repo     | 0   |
| Germany               | [0hEve/lean-german-law](https://github.com/0hEve/lean-german-law)                                                           | Federal law; cross-references checked                                                                              | see repo     | 0   |
| Germany               | [FelixGraeber/leanrecht](https://github.com/FelixGraeber/leanrecht)                                                         | Federal law at a chosen date: reference faults, and Bundestag bills checked against all federal law (Rust, Lean 4) | not detected | 0   |
| Germany               | [moersberger-cmd/arbzg-check](https://github.com/moersberger-cmd/arbzg-check)                                               | Working Time Act and Young Persons Protection Act checks (Python, JavaScript)                                      | MIT          | 0   |
| Italy                 | [dg996/dvns-law](https://github.com/dg996/dvns-law)                                                                         | References to repealed provisions and formal errors                                                                | MIT          | 32  |
| Italy                 | [VKappaKV/Lupo](https://github.com/VKappaKV/Lupo)                                                                           | Constitutional and statutory law, from Normattiva                                                                  | not detected | 0   |
| Spain                 | [alektebel/boe2lean](https://github.com/alektebel/boe2lean)                                                                 | Statutes from the BOE, starting with the Workers' Statute                                                          | not detected | 1   |
| Spain                 | [PabloPC05/lean-ley-espanola](https://github.com/PabloPC05/lean-ley-espanola)                                               | Spanish legislation, starting with the Constitution                                                                | Apache-2.0   | 0   |
| Switzerland           | [swissspidy/lean-ch-law](https://github.com/swissspidy/lean-ch-law)                                                         | Federal acts and ordinances in force                                                                               | Apache-2.0   | 1   |
| Austria               | [haraldschilly/austrian-law-lean](https://github.com/haraldschilly/austrian-law-lean)                                       | Austrian law, provision by provision, with case law per rule                                                       | Apache-2.0   | 3   |
| Sweden                | [GustavFredrikson/lean-swedish-law](https://github.com/GustavFredrikson/lean-swedish-law)                                   | Statutes (SFS): structure, cross-references, faults                                                                | CC0-1.0      | 0   |
| Norway                | [olebird/lean-norway-law](https://github.com/olebird/lean-norway-law)                                                       | Laws and regulations in force                                                                                      | CC0-1.0      | 0   |
| Denmark               | [UALNT/lean-danish-law](https://github.com/UALNT/lean-danish-law)                                                           | Legislation from Retsinformation (LexDania XML)                                                                    | not detected | 0   |
| Netherlands           | [grootstebozewolf/nl-law-rocq](https://github.com/grootstebozewolf/nl-law-rocq)                                             | Income tax (Wet IB 2001, box 1, 2026) (Rocq)                                                                       | EUPL-1.2     | 0   |
| Poland                | [michalasobczak/nomystria-polskie-prawo-lean](https://github.com/michalasobczak/nomystria-polskie-prawo-lean)               | Constitution and 1,176 statutes in force                                                                           | not detected | 4   |
| Poland                | [ok-co/pllex](https://github.com/ok-co/pllex)                                                                               | Statutes, built on lexifina/poland-law                                                                             | not detected | 0   |
| Poland                | [marekkowalczyk/polish-law-lean](https://github.com/marekkowalczyk/polish-law-lean)                                         | Statutes and case law, built on LegalLean                                                                          | MIT          | 0   |
| Poland                | [zmrlk/lean-prawo](https://github.com/zmrlk/lean-prawo)                                                                     | Selected Polish provisions with machine-checked proofs                                                             | MIT          | 0   |
| Czechia               | [thewulf7/lean-cz-law](https://github.com/thewulf7/lean-cz-law)                                                             | Laws in force (Sbírka zákonů) (Lean 4, Rust)                                                                       | not detected | 0   |
| Czechia               | [darwin/lean-czech-law](https://github.com/darwin/lean-czech-law)                                                           | Personal income tax (586/1992 Sb.)                                                                                 | MIT          | 0   |
| Hungary               | [tomzorz/lean-hu-law](https://github.com/tomzorz/lean-hu-law)                                                               | Hungarian law as data; cross-references checked                                                                    | CC0-1.0      | 0   |
| Romania               | [lexifina/lean-romania-law](https://github.com/lexifina/lean-romania-law)                                                   | Law in force                                                                                                       | CC0-1.0      | 0   |
| Turkey                | [mfurkanakinci/lean-turkish-law](https://github.com/mfurkanakinci/lean-turkish-law)                                         | Citation graph audit and legal calculators                                                                         | MIT          | 0   |
| Russia                | [MicaelZaretsky/rflaw](https://github.com/MicaelZaretsky/rflaw)                                                             | Russian law and tax                                                                                                | MIT          | 0   |

### Asia and Pacific

| Where        | Project                                                                                                             | Covers                                                                                    | Licence      | ★   |
| ------------ | ------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- | ------------ | --- |
| China        | [YinkaiYu/lean-cn-law](https://github.com/YinkaiYu/lean-cn-law)                                                     | PRC statutory law                                                                         | see repo     | 10  |
| China        | [laubeing-droid/legal-math-modeling](https://github.com/laubeing-droid/legal-math-modeling)                         | Chinese statute law: deontic logic, evidence, periods and argument, about 680 Lean files  | see repo     | 4   |
| China        | [ai-yang/china-law-lean-atlas](https://github.com/ai-yang/china-law-lean-atlas)                                     | Civil Code and three tax laws                                                             | not detected | 1   |
| China        | [hrf666666/china-tax-lean](https://github.com/hrf666666/china-tax-lean)                                             | Mainland tax and tax procedure                                                            | MIT          | 0   |
| China        | [liyiliuxingyu/china-criminal-law-formalization](https://github.com/liyiliuxingyu/china-criminal-law-formalization) | Criminal Law, article by article                                                          | not detected | 0   |
| China: Macau | [Witmanyin/lean-macau-law](https://github.com/Witmanyin/lean-macau-law)                                             | Chinese and Portuguese legislation                                                        | see repo     | 0   |
| Taiwan       | [yu2001-s/lean-tw-law](https://github.com/yu2001-s/lean-tw-law)                                                     | Laws in force: structure and logic                                                        | not detected | 0   |
| Japan        | [takahiroanno/ai-law-refactoring](https://github.com/takahiroanno/ai-law-refactoring)                               | Candidate amendments to outdated rules; shared modules across statutes (Python)           | MIT          | 22  |
| Japan        | [JUCK-Kurohasu/law-jp-lean](https://github.com/JUCK-Kurohasu/law-jp-lean)                                           | Statutes from the e-Gov API: faults and conflicts                                         | see repo     | 3   |
| Japan        | [Unjuno/japan-tax-law-lean](https://github.com/Unjuno/japan-tax-law-lean)                                           | Tax law                                                                                   | MIT          | 2   |
| Japan        | [bokuweb/lawean](https://github.com/bokuweb/lawean)                                                                 | Amending laws applied as patches to statute text                                          | see repo     | 2   |
| Japan        | [eightman999/jp-law-lean](https://github.com/eightman999/jp-law-lean)                                               | Statutes: cited articles, paragraphs and items exist                                      | Apache-2.0   | 1   |
| Japan        | [takanotaiga/jp-law-verification-](https://github.com/takanotaiga/jp-law-verification-)                             | Every revision in the e-Gov archive: structure and citations                              | not detected | 0   |
| Japan        | [matchy126/jobungo](https://github.com/matchy126/jobungo)                                                           | A language for Japanese laws in three-valued logic: true, false, human judgment (Jobungo) | MIT          | 0   |
| South Korea  | [jhhuh/deontic](https://github.com/jhhuh/deontic)                                                                   | The Civil Act as type-level programs with defeasibility (Haskell)                         | AGPL-3.0     | 6   |
| South Korea  | [klaw-lean4/klaw-lean4](https://github.com/klaw-lean4/klaw-lean4)                                                   | Compiler and verifier for Korean statutes (Python, Lean 4)                                | Apache-2.0   | 2   |
| South Korea  | [kuil09/korea-constitution-lean](https://github.com/kuil09/korea-constitution-lean)                                 | The Constitution                                                                          | not detected | 2   |
| South Korea  | [taylee9809/budongsan-tax](https://github.com/taylee9809/budongsan-tax)                                             | Real-estate taxes, each result with its statutory basis (Python)                          | AGPL-3.0     | 2   |
| South Korea  | [seungmiyoon/lean-law-ext](https://github.com/seungmiyoon/lean-law-ext)                                             | Regulations: three-valued verdicts, effective dates, rank of norms                        | not detected | 1   |
| South Korea  | [hermesheekon-ctrl/FormalizeLaw-KR](https://github.com/hermesheekon-ctrl/FormalizeLaw-KR)                           | Statutes, starting with tax law                                                           | see repo     | 0   |
| India        | [Wolfgangrush/dpdp-law-to-code](https://github.com/Wolfgangrush/dpdp-law-to-code)                                   | Digital Personal Data Protection Act 2023, sections 5-16 (Python)                         | MIT          | 2   |
| India        | [saientropy/lean-indian-law](https://github.com/saientropy/lean-indian-law)                                         | Constitution, Central and State Acts, subordinate legislation                             | see repo     | 0   |
| India        | [syedazeez337/lean-indian-constitution](https://github.com/syedazeez337/lean-indian-constitution)                   | The Constitution: articles, schedules, cross-references                                   | see repo     | 0   |
| India        | [pragyaangaur/BNS-Lean-Check](https://github.com/pragyaangaur/BNS-Lean-Check)                                       | Bharatiya Nyaya Sanhita, 2023                                                             | MIT          | 0   |
| India        | [sayyadirfanali/dhaal](https://github.com/sayyadirfanali/dhaal)                                                     | Income Tax Act 2025: rebate and cess                                                      | MIT          | 0   |
| Indonesia    | [thoriqakbar0/hukum-id-lean](https://github.com/thoriqakbar0/hukum-id-lean)                                         | Law and tax rules, versioned                                                              | MIT          | 7   |
| Indonesia    | [Ilmialfa/undang](https://github.com/Ilmialfa/undang)                                                               | A specification language and deontic model checker for Indonesian contracts (UNDANG)      | MIT          | 0   |
| Vietnam      | [muahahaha55/LexProof](https://github.com/muahahaha55/LexProof)                                                     | Law 44/2019 on alcohol harm                                                               | not detected | 1   |
| Australia    | [chaitanyarahalkar/australia-lean](https://github.com/chaitanyarahalkar/australia-lean)                             | Commonwealth law in force: Constitution, Acts, legislative instruments                    | CC0-1.0      | 0   |

## Frameworks and templates

Lean libraries and templates for legal rules, not tied to one jurisdiction.

| Project                                                                                                   | Covers                                                                                    | Licence      | ★   |
| --------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- | ------------ | --- |
| [edu-ap/legal-lean](https://github.com/edu-ap/legal-lean)                                                 | LegalLean: laws as types, with the limit of what can be formalised as a type              | MIT          | 8   |
| [bjoernkjoshanssen/deontic](https://github.com/bjoernkjoshanssen/deontic)                                 | Deontic logic: contrary-to-duty obligations                                               | not detected | 2   |
| [samarthg123/math157-finalproject-law-lean](https://github.com/samarthg123/math157-finalproject-law-lean) | Contract law doctrine (course project)                                                    | not detected | 1   |
| [pascalandy/lean-corpus-template](https://github.com/pascalandy/lean-corpus-template)                     | Template to turn any rules corpus into Lean data with kernel checks                       | MIT          | 0   |
| [anosatsuk124/intensional-law](https://github.com/anosatsuk124/intensional-law)                           | Legal concepts, interpretation and sources, with a library per jurisdiction (Japan first) | Apache-2.0   | 0   |
| [Coeternal-LLC/law-dsl](https://github.com/Coeternal-LLC/law-dsl)                                         | A legislative drafting language, with evidence, authority and reliance rules              | not detected | 0   |
| [mehdievaltimes/legalean](https://github.com/mehdievaltimes/legalean)                                     | Statute excerpts to deontic rules; conflicts proved                                       | MIT          | 0   |
| [Sashamine/verified-contract-settlement](https://github.com/Sashamine/verified-contract-settlement)       | Multi-issue contract settlements, verified                                                | MIT          | 0   |
| [vinicius-pi/SeldenLean](https://github.com/vinicius-pi/SeldenLean)                                       | Precedential constraint (Horty), replayed on ECtHR Article 6 cases                        | Apache-2.0   | 0   |
| [vinicius-pi/PrecedentLean-Capstone](https://github.com/vinicius-pi/PrecedentLean-Capstone)               | Rulings that must be legal under every reading of earlier decisions                       | Apache-2.0   | 0   |
| [sayyadirfanali/murabaha](https://github.com/sayyadirfanali/murabaha)                                     | A Murabaha (cost-plus deferred sale) contract as checked invariants                       | MIT          | 0   |

## Tools

Search, comparison, testing and analysis around formalisations.

| Project                                                                                     | Covers                                                                            | Licence      | ★   |
| ------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- | ------------ | --- |
| [eliask/lawvm](https://github.com/eliask/lawvm)                                             | Amendment acts compiled into point-in-time legal text                             | MIT          | 14  |
| [edithatogo/rac-conformance](https://github.com/edithatogo/rac-conformance)                 | Conformance tests and interchange contracts across rules-as-code engines          | Apache-2.0   | 1   |
| [snissn/lean-us-law-index](https://github.com/snissn/lean-us-law-index)                     | Search and fault atlas for lexifina/lean-us-law                                   | not detected | 0   |
| [bkharrat/lexpro-errors](https://github.com/bkharrat/lexpro-errors)                         | Map of the errors in US federal law, from lexifina/lean-us-law                    | MIT          | 0   |
| [yuumani/jalaw-lineage](https://github.com/yuumani/jalaw-lineage)                           | Stable IDs for Japanese provisions across renumbering                             | MIT          | 0   |
| [lexifina/tax-calculator-search](https://github.com/lexifina/tax-calculator-search)         | Official tax calculators checked against lexifina/lean-tax-models and the statute | CC0-1.0      | 0   |
| [lexifina/tax-calculator-benchmarks](https://github.com/lexifina/tax-calculator-benchmarks) | Test cases for checking tax calculators against lexifina/lean-tax-models          | CC0-1.0      | 0   |
| [PolicyEngine/crosscheck](https://github.com/PolicyEngine/crosscheck)                       | A shared row format for comparing tax-benefit models case by case                 | MIT          | 0   |

## Other languages and engines

Rules as code outside Lean. Older and wider than the Lean projects; a selection, not a survey.

| Project                                                                                                           | Covers                                                                                   | Licence      | ★    |
| ----------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- | ------------ | ---- |
| [IRS-Public/direct-file](https://github.com/IRS-Public/direct-file)                                               | US tax filing built on the Fact Graph (Fact Graph)                                       | see repo     | 4800 |
| [CatalaLang/catala](https://github.com/CatalaLang/catala)                                                         | A language for code written beside the legal text it implements (Catala)                 | Apache-2.0   | 2477 |
| [IRS-Public/fact-graph](https://github.com/IRS-Public/fact-graph)                                                 | US tax law as a graph of facts and rules (Fact Graph)                                    | see repo     | 435  |
| [betagouv/mon-entreprise](https://github.com/betagouv/mon-entreprise)                                             | French social contributions and taxes (Publicodes)                                       | MIT          | 339  |
| [PSLmodels/Tax-Calculator](https://github.com/PSLmodels/Tax-Calculator)                                           | US federal income and payroll tax (Python)                                               | see repo     | 328  |
| [openfisca/openfisca-france](https://github.com/openfisca/openfisca-france)                                       | French tax and benefits (OpenFisca)                                                      | not detected | 322  |
| [openfisca/openfisca-core](https://github.com/openfisca/openfisca-core)                                           | Engine for tax and benefit law as code (OpenFisca)                                       | AGPL-3.0     | 254  |
| [MLanguage/mlang](https://github.com/MLanguage/mlang)                                                             | French income tax (M)                                                                    | GPL-3.0      | 205  |
| [PolicyEngine/policyengine-us](https://github.com/PolicyEngine/policyengine-us)                                   | US tax and benefits (Python)                                                             | AGPL-3.0     | 182  |
| [Lexpedite/blawx](https://github.com/Lexpedite/blawx)                                                             | Block-based rules as code (s(CASP))                                                      | MIT          | 162  |
| [accordproject/cicero-template-library](https://github.com/accordproject/cicero-template-library)                 | Executable contract clauses (Accord)                                                     | Apache-2.0   | 89   |
| [ttsim-dev/gettsim](https://github.com/ttsim-dev/gettsim)                                                         | German taxes and transfers (Python)                                                      | AGPL-3.0     | 75   |
| [cool-japan/legalis](https://github.com/cool-japan/legalis)                                                       | Parsing, analysing and simulating statutes (Rust)                                        | Apache-2.0   | 58   |
| [oasis-tcs/legalruleml](https://github.com/oasis-tcs/legalruleml)                                                 | OASIS standard XML for legal rules (LegalRuleML)                                         | see repo     | 56   |
| [PolicyEngine/policyengine-uk](https://github.com/PolicyEngine/policyengine-uk)                                   | UK tax and benefits (Python)                                                             | AGPL-3.0     | 54   |
| [SWI-Prolog/sCASP](https://github.com/SWI-Prolog/sCASP)                                                           | Goal-directed answer set programming, used for legal rules (s(CASP))                     | Apache-2.0   | 50   |
| [BetterRules/openfisca-aotearoa](https://github.com/BetterRules/openfisca-aotearoa)                               | New Zealand legislation (OpenFisca)                                                      | AGPL-3.0     | 45   |
| [openfisca/country-template](https://github.com/openfisca/country-template)                                       | Template for modelling a country's tax and benefits (OpenFisca)                          | AGPL-3.0     | 45   |
| [NederlandseDigitaleDienst/regelrecht](https://github.com/NederlandseDigitaleDienst/regelrecht)                   | Dutch law as executable rules, traced to the text (YAML, Rust)                           | EUPL-1.2     | 31   |
| [sboghossian/nomos](https://github.com/sboghossian/nomos)                                                         | A language for legal rules with jurisdiction, validity dates and defeasibility (Nomos)   | see repo     | 23   |
| [LogicalContractsOrg/LogicalEnglish2](https://github.com/LogicalContractsOrg/LogicalEnglish2)                     | Rules and regulations in controlled English (Prolog)                                     | Apache-2.0   | 22   |
| [PolicyEngine/policyengine-canada](https://github.com/PolicyEngine/policyengine-canada)                           | Canadian tax and benefits (Python)                                                       | AGPL-3.0     | 20   |
| [Smart-Contract-Modelling-uOttawa/Symboleo-IDE](https://github.com/Smart-Contract-Modelling-uOttawa/Symboleo-IDE) | Contracts as obligations and powers, model-checked (Symboleo)                            | MIT          | 20   |
| [CatalaLang/catala-examples](https://github.com/CatalaLang/catala-examples)                                       | French benefits, income tax, succession and more (Catala)                                | Apache-2.0   | 19   |
| [gvdgdo/Defeasible-Deontic-Logic](https://github.com/gvdgdo/Defeasible-Deontic-Logic)                             | Defeasible deontic logic (ASP)                                                           | not detected | 18   |
| [legalese/l4-ide](https://github.com/legalese/l4-ide)                                                             | L4, a typed language for legal rules and contracts (L4)                                  | see repo     | 17   |
| [dapreco/daprecokb](https://github.com/dapreco/daprecokb)                                                         | GDPR as deontic rules (LegalRuleML)                                                      | not detected | 9    |
| [TheAxiomFoundation/axiom-rules-engine](https://github.com/TheAxiomFoundation/axiom-rules-engine)                 | RuleSpec compiler and runtime for executable law (RuleSpec)                              | MIT          | 6    |
| [ovidiomanteiga/deolingo](https://github.com/ovidiomanteiga/deolingo)                                             | Deontic logic solver (ASP)                                                               | MIT          | 6    |
| [stipula-language/stipula](https://github.com/stipula-language/stipula)                                           | A language for legal contracts (Stipula)                                                 | not detected | 4    |
| [BrainyBlaze/mistaber](https://github.com/BrainyBlaze/mistaber)                                                   | Jewish law (halacha) under several authorities (ASP)                                     | Apache-2.0   | 4    |
| [eflint/haskell-implementation](https://gitlab.com/eflint/haskell-implementation) (GitLab)                        | eFLINT, a language for executable norm specifications: reference implementation (eFLINT) | BSD-3-Clause | 4    |
| [TheAxiomFoundation/rulespec-us](https://github.com/TheAxiomFoundation/rulespec-us)                               | US federal rules (RuleSpec)                                                              | CC-BY-4.0    | 3    |
| [francois-hublet/lex](https://github.com/francois-hublet/lex)                                                     | Legal requirements turned into enforceable security policies (Lex)                       | not detected | 3    |
| [legalese/commons](https://github.com/legalese/commons)                                                           | Existing legal text in L4, many Singapore Acts (L4)                                      | Apache-2.0   | 2    |
| [laubeing-droid/juris-calculus](https://github.com/laubeing-droid/juris-calculus)                                 | A replayable legal reasoning kernel, built on legal-math-modeling (Python)               | MIT          | 2    |
| [Futuruna/futuruna](https://github.com/Futuruna/futuruna)                                                         | A language for laws, contracts and policies you can run, test and audit (Futuruna)       | MIT          | 2    |
| [I-O-Logic/iol-workbench](https://github.com/I-O-Logic/iol-workbench)                                             | Reasoner for input/output logics of norms (JavaScript)                                   | GPL-3.0      | 2    |
| [mjbommar/axeyum](https://github.com/mjbommar/axeyum)                                                             | Solver and proof stack used on statute encodings (Rust, SMT)                             | Apache-2.0   | 1    |
| [TheAxiomFoundation/rulespec-tw](https://github.com/TheAxiomFoundation/rulespec-tw)                               | Taiwan: pilot encoding of the Statute for Industrial Innovation art. 10-1 (RuleSpec)     | not detected | 1    |
| [vvaldo1/catala-tax](https://github.com/vvaldo1/catala-tax)                                                       | US federal income tax, 2025 (Catala)                                                     | AGPL-3.0     | 0    |
| [grantcv1/eu-gdpr-2016-679](https://github.com/grantcv1/eu-gdpr-2016-679)                                         | The GDPR in Akoma Ntoso and LegalRuleML (Akoma Ntoso, LegalRuleML)                       | MIT          | 0    |
| [openfisca/openfisca-CH-SG](https://github.com/openfisca/openfisca-CH-SG)                                         | Canton of St. Gallen tax and benefits (OpenFisca)                                        | AGPL-3.0     | 0    |

## Other lists

Lists that overlap with this one.

| Project                                                                                             | Covers                                                       | Licence      | ★   |
| --------------------------------------------------------------------------------------------------- | ------------------------------------------------------------ | ------------ | --- |
| [legalese/legal-formalization-resources](https://github.com/legalese/legal-formalization-resources) | Who is formalising law, with what, and where to get the text | not detected | 3   |
| [lszoszk/lean-law-map](https://github.com/lszoszk/lean-law-map)                                     | Map of Lean law projects, with a synthesis of their methods  | not detected | 0   |

<!-- list:end -->

## Notes

- A listing is not an endorsement. Descriptions follow each project's own, shortened. We have not built or checked the projects of others.
- In the Licence column, *not detected* means GitHub or GitLab found no licence file in the repository.
- Many repositories are days old and change daily. To correct an entry, open an issue or a pull request.
- Maintained by [Lexifina](https://lexifina.com). The index is CC0: copy it freely.
