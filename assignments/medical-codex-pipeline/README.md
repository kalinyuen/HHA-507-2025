<p>data source links:</p>
<ul>
<li>snowmed: https://www.nlm.nih.gov/healthit/snomedct/archive.html</li>
<li>icd10cm: https://www.cms.gov/medicare/coding-billing/icd-10-codes </li>
<li>icd10who: https://icdcdn.who.int/icd10/index.html</li>
<li>hcpcs: https://www.cms.gov/medicare/coding-billing/healthcare-common-procedure-system/quarterly-update </li>
<li>loinc: https://loinc.org/downloads/</li>
<li>rxnorm: https://www.nlm.nih.gov/research/umls/rxnorm/docs/rxnormfiles.html</li>
<li>npi: https://download.cms.gov/nppes/NPI_Files.html</li>
</ul>

<p>setup - our directory to run code: HHA507-2025/assignments/medical-codex-pipeline</p>
<p>usage example: loinc.csv is placed into input folder, then cleaned using loinc_processor.py that creates a smaller dataframe df_small, which is then generated into a csv file in output folder using common_functions.py from utils folder within loinc_processor.py</p>
