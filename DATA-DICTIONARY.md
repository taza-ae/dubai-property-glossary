# Data dictionary

`data/glossary.csv` and `data/glossary.json` hold the same rows, one per term. Files are UTF-8; Arabic is stored
without short vowel marks, as in the sources.

| Column | Meaning |
|---|---|
| `id` | Short stable key of the term, used for links (`GLOSSARY.md#<id>`) |
| `term_en` | The English term, as Dubai laws and DLD services use it in English |
| `term_ar` | The Arabic term, written exactly as found in the source named in `source_ar` |
| `transliteration` | A plain Latin reading of the Arabic, for pronunciation |
| `category` | Subject group (see below) |
| `definition_en` | A short definition in our own words |
| `defined_in` | The law and article that define or govern the term, if any |
| `timeline_id` | The matching row in [dubai-property-law-timeline](https://github.com/taza-ae/dubai-property-law-timeline) |
| `dld_field` | Where the term appears in the DLD open data: `column=value` in the transactions file (e.g. `procedure_name_en=Sell`), `file:column=value` for other files (e.g. `valuation:procedure_name_en=Property Evaluation`), a column name, or a file name |
| `dld_label_ar` | The Arabic label of that value in the DLD file, when it differs from `term_ar` |
| `related` | Ids of related terms, separated by `;` |
| `also_known_as` | Other English names in common use, separated by `;` |
| `source_ar` | The official source in which `term_ar` was found letter for letter |
| `source_ar_url` | Link to that source |
| `taza_url` | A taza.ae page that explains the term in practice, if there is one |

Categories: `institutions`, `registration`, `rights`, `off-plan`, `joint-ownership`, `tenancy`, `disputes`,
`finance`, `transactions`, `fees`, `brokerage`, `valuation`, `property-types`, `timeshare`, `acquisition`, `residence`.

`data/glossary.json` wraps the rows in an object with `name`, `publisher`, `url`, `license`, `credit`, `count` and
`terms`.

`data/sources.csv` lists each official source with its link and the number of terms found in it.

## DLD open-data files

Unprefixed `column=value` entries refer to the DLD transactions file; `project_status=` to the projects file;
`contract_reg_type_en=` to the rent contracts file; `service_category_name_en=` to the owners' association service
charges file. The files are published on [Dubai Pulse / data.dubai](https://data.dubai/); see
[dubai-open-property-data](https://github.com/taza-ae/dubai-open-property-data) for what each holds.
