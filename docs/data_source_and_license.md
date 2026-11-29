# Data source and license

- **Dataset:** Brazilian E-Commerce Public Dataset by Olist
- **Source:** Kaggle — https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
- **Version:** current Kaggle version (no. 2), last updated 2021-10-01
- **Raw files:** the nine CSV files kept in `data/raw/` — not committed to Git (see `.gitignore` and `data/README.txt` for download instructions)
- **License:** CC BY-NC-SA 4.0 — https://creativecommons.org/licenses/by-nc-sa/4.0/
- **Redistribution:** the source CSV files are not committed to this repository; download them from the official source. Two committed files are derivatives of the dataset and are shared under **CC BY-NC-SA 4.0** (attribution: Brazilian E-Commerce Public Dataset by Olist / Kaggle), for non-commercial use and under the same license:
  - `Excel_Analysis/check_Olist.xlsx` — embeds copies of the complete orders and items tables for independent formula reconciliation.
  - `Jev_Analysis/jev_results.csv` — embeds the anonymized Portuguese `review_comment_message` text and identifiers of the 2,745 classified late low-score reviews alongside model-assigned complaint labels.

## License conditions

- **Attribution:** credit the dataset to Olist / the Kaggle page.
- **Non-commercial:** the dataset may not be used for commercial purposes.
- **Share-alike:** adaptations must be shared under the same license.

## Notes

- Review texts are anonymized: references to companies and partners were replaced with Game of Thrones house names (per the official dataset description).
- `olist_sellers_dataset.csv` and `olist_geolocation_dataset.csv` are kept as originals but are not used in the base analysis.
