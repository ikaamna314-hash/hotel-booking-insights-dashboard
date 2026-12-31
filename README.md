# Hotel Booking Insights Dashboard

## Project overview
An Exploratory Data Analysis dashboard for hotel booking demand. It provides ten required visualizations, KPI cards, and six controls that filter the same dataset together.

## Important dataset note
The ZIP includes `data/hotel_bookings_sample.csv`, a **synthetic starter sample** created only so the app can be tested immediately. It is not the original research dataset and must not be described as real hotel booking observations in the submitted report.

For the final university submission, download the original **Hotel Booking Demand** dataset and place the original CSV at `data/hotel_bookings.csv` (keep the downloaded filename if your instructor requires it; update `app.py` if you use a different filename).
- Dataset paper: Antonio, N., de Almeida, A. & Nunes, L. (2019), *Hotel booking demand datasets*, Data in Brief 22, 41–49.
- DOI: https://doi.org/10.1016/j.dib.2018.11.126
- Open-access license: CC BY 4.0 (as stated by the published paper).
- Kaggle download page: https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand
- A public mirror is described at: https://github.com/rfordatascience/tidytuesday/tree/master/data/2020/2020-02-11

The original combined dataset is commonly documented as 119,390 rows and 32 columns. Verify these figures after downloading.

## Features
- KPI cards: filtered bookings, cancellation rate, average daily rate, average stay.
- Required charts: pie, histogram, line, bar, scatter, box, heatmap, area, count, violin.
- Six filters: hotel type, market segment, meal plan, country keyword search, ADR range slider, arrival-date range, plus booking-status selector and reset button.
- Cleaning demonstration: numeric median imputation, categorical mode imputation, duplicate removal.
- CSV export of filtered records.

## Folder structure
```text
Hotel_Booking_Dashboard/
├── data/
│   └── hotel_bookings_sample.csv
├── notebooks/
│   └── analysis.ipynb
├── app.py
├── charts.py
├── filters.py
├── requirements.txt
└── README.md
```

## Installation (Windows)
1. Install Python 3.11 or 3.12 from https://www.python.org/downloads/ and select **Add Python to PATH**.
2. Install VS Code from https://code.visualstudio.com/.
3. Open this project folder in VS Code.
4. Open Terminal → New Terminal and run:
```bash
py -m venv .venv
.venv\\Scripts\\activate
py -m pip install -r requirements.txt
streamlit run app.py
```
If `py` is not recognized, reinstall Python and enable PATH, then restart VS Code.

## Deployment
1. Push this complete folder to a GitHub repository.
2. Sign in to https://share.streamlit.io/ using an account connected to GitHub.
3. Choose the repository, branch `main`, and main file `app.py`.
4. Deploy. Test the public URL in a private/incognito browser window.
5. Ensure the original CSV is committed to the repository if the assignment requires the dataset in GitHub. Do not upload private or restricted data.

## Dataset cleaning and analysis
The app creates `arrival_date`, `total_nights`, `total_guests`, and `booking_status`. Missing numeric values are filled with medians; missing categorical values are filled with modes; duplicate rows are removed. The dashboard displays the cleaning counts.

## Academic integrity
This project is a starter implementation. The student should run it, verify the results against the original dataset, add their own interpretation of findings, and be prepared to explain each chart and cleaning decision. The sample CSV is synthetic and must be replaced before final submission.
