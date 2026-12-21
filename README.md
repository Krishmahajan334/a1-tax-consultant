# A1 Tax Consultant — Client Website

> **Client Work** — Designed, developed, and deployed by **Krish Mahajan** for **A1 Tax Consultant** (Priyanjali Gupta), a tax, accounting, and business licensing consultancy in Nanak Nagar, Jammu.

**Live Website:** https://a1taxconsultant.netlify.app/ *(Currently deployed via Netlify while the client is in the process of acquiring a custom domain.)*

## Project Scope & Deliverables

- **End-to-End Web Development:** Responsive multi-page business website tailored to the client's brand, services, and local clientele.
- **Lead Generation & Client Flow:** Direct WhatsApp consultation CTAs, interactive service inquiry prompts, and contact/thank-you pages.
- **SEO & Local Discovery:** Structured JSON-LD (`AccountingService`) schema, canonical URLs, `robots.txt`, and `sitemap.xml`.
- **Deployment & Maintenance:** Hosted on Netlify with custom maintenance page support.

## Pages & Features

- **Home (`index.html`)** — Hero section, core service highlights, animated client statistics, and direct WhatsApp consultation CTA.
- **Services (`services.html`)** — Detailed service catalog covering FSSAI Food License, GST Returns & Filing, Income Tax Returns (ITR), Company Incorporation, PAN & DSC Services, MSME / Udyam Registration, Trademark Registration, Shop & Establishment License, GeM Registration, LEI Code Registration, and Busy Accounting Software, with interactive service inquiry prompts.
- **About Us (`about.html`)** — Firm overview, credentials, and client-first approach.
- **Contact (`contact.html`)** & **Thank You (`thankyou.html`)** — Inquiry form, office address, phone/WhatsApp links, and QR code assets.
- **SEO & Metadata** — Structured JSON-LD (`AccountingService`) schema, canonical URLs, `robots.txt`, and `sitemap.xml`.
- **Interactive UI (`script.js`)** — Mobile navigation drawer, smooth scrolling, intersection-observer reveal animations, animated stat counters, and dynamic WhatsApp service prompts.

## Tech Stack

- **Frontend:** HTML5, CSS3 (`style.css`, `maintenance.css`), Vanilla JavaScript (`script.js`)
- **Typography & Icons:** Google Fonts (`Poppins`, `Open Sans`), Font Awesome 6
- **Hosting:** Netlify (https://a1taxconsultant.netlify.app/)

## Project Structure

```text
├── index.html          # Landing page
├── services.html       # Full services directory
├── about.html          # About the consultancy
├── contact.html        # Contact details & inquiry form
├── thankyou.html       # Form submission confirmation page
├── style.css           # Main stylesheet
├── script.js           # UI interactions & animations
├── robots.txt          # Search engine crawl rules
├── sitemap.xml         # XML sitemap
└── ...                 # Images, flyers, QR assets, and utility scripts
```

## Running Locally

Open `index.html` directly in a browser or serve the folder with any static server:

```bash
python3 -m http.server 8000
```

