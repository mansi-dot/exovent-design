EXOVENT DESIGN — Django Website (Windows + VS Code)
==================================================

IS ZIP ME KYA HAI
-----------------
- Professional responsive website: Home, About, Services, Portfolio, Contact
- EXOVENT original logo and company profile PDF link (open + download from browser)
- Gaurav Rubber Udyog: your four uploaded original photos in a separate gallery
- Rajdhani gallery. Additional projects can be added from Django Admin when their own verified photos are available.
- Full-screen photo viewer: Previous / Next, counter, Escape and arrow-key support
- Contact enquiry saved in SQLite database
- Email notification via SMTP environment settings
- WhatsApp prefilled enquiry link after form submission
- Django Admin: enquiries, projects and gallery photos management
- Static/media settings and production deployment configuration

WINDOWS PAR RUN KAISE KAREIN
----------------------------
1. ZIP extract karein. EXOVENT_DESIGN_WEBSITE folder VS Code me open karein.
2. VS Code Terminal > New Terminal.
3. Commands:

   py -m venv venv
   venv\Scripts\activate
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py check
   python manage.py runserver

4. Website: http://127.0.0.1:8000/
5. Admin:   http://127.0.0.1:8000/admin/

CONTACT EMAIL KO ENABLE KARNA (IMPORTANT)
----------------------------------------
Email password code me hard-code nahi kiya gaya hai. Security ke liye environment file use hoti hai.
1. .env.example ki copy banakar uska naam .env rakhein.
2. SMTP values bharein: EMAIL_HOST, EMAIL_PORT, EMAIL_USE_TLS, EMAIL_HOST_USER,
   EMAIL_HOST_PASSWORD, DEFAULT_FROM_EMAIL aur EXOVENT_ENQUIRY_EMAIL.
3. Gmail use kar rahe hain to Google Account se 2-Step Verification on karke App Password
   banayein. Normal Gmail password yahan use na karein.
4. Project automatically .env file read karta hai. Values edit karne ke baad server restart karein.

A successful form submission is stored in Admin even if SMTP is not configured. The success page
will tell you if the email notification could not be sent. WhatsApp opens with the enquiry text;
the visitor must press Send in WhatsApp.

ADMIN ME PROJECT / PHOTOS ADD KARNA
-----------------------------------
1. /admin/ open karein aur superuser se login karein.
2. Projects > Add Project: title, slug, subtitle, cover image set karein.
3. Same Project edit screen ke neeche Project images inline me photo upload karein.
4. Display order set karein. Is Published tick se website par show/hide karein.
5. Enquiries section me customer enquiries read/search karein aur Is contacted update karein.

COMPANY PROFILE PDF
-------------------
Navbar me Company Profile (PDF icon) par click karne se PDF new tab me khulta hai.
Browser PDF viewer se download bhi kar sakte hain.

LIVE DEPLOYMENT CHECKLIST
------------------------
- Hosting par Python/Django support hona chahiye (Render, Railway, VPS, etc.).
- PostgreSQL database banayein aur DATABASE_URL set karein.
- DJANGO_DEBUG=False set karein.
- DJANGO_SECRET_KEY ko long random secret se replace karein.
- DJANGO_ALLOWED_HOSTS me actual domain (e.g. exoventdesign.in,www.exoventdesign.in) add karein.
- CSRF_TRUSTED_ORIGINS me https:// domain add karein.
- SMTP environment variables set karein; test enquiry submit karke inbox/spam check karein.
- Build/release command: python manage.py migrate && python manage.py collectstatic --noinput
- Start command: gunicorn config.wsgi:application
- Media uploads ke liye persistent disk/object storage configure karein. Local media folder ephemeral
  hosting par permanent nahi hota.
- Domain DNS + HTTPS/SSL configure karein.
- Deployment ke baad createsuperuser chalayein aur Admin login test karein.

IMPORTANT HONEST NOTES
----------------------
- Local website is ready to run after installing requirements and migrations.
- Real email delivery requires valid SMTP credentials; no credentials are included in this ZIP.
- A real public live website requires hosting, database, domain DNS and SMTP configuration.
- Instagram link is included. LinkedIn/YouTube are not added because official pages were not provided.
- Address is intentionally removed from the website. Phone and email remain.


LATEST DESIGN UPDATE
- Hero section me company-name-free premium 3D exhibition stall visual add kiya gaya hai.
- Homepage Selected Work me Gaurav Rubber Udyog ka logo tile hai; click karne par portfolio me uski 4 original photos khulti hain.
- Company Profile link par PDF badge hai, arrow nahi.
- Footer me Instagram aur WhatsApp icons side-by-side hain; floating WhatsApp button hata diya gaya hai.
- Footer me address nahi dikhaya jata; phone aur email wahi rakhe gaye hain.


FINAL UPDATE — 15 DECEMBER 2026
------------------------------
- Hero image is the generated premium 3D exhibition stall concept; it contains no client/company name.
- The homepage Gaurav Rubber tile displays only the isolated emblem (not a stall photo). Clicking it opens the Gaurav Rubber project gallery with all four original angles.
- The Gaurav gallery images are kept separate from Rajdhani. A wrongly labelled additional project containing a duplicate Gaurav image is removed; add other clients only with their own photos in Admin.
- Company Profile links use a PDF badge, not an arrow.
- Address/location text is removed; existing company phone number and email are retained.
- Instagram and WhatsApp icons appear next to each other in the footer. No floating WhatsApp button is rendered.
\n\nLATEST PORTFOLIO FIX — 15 DECEMBER 2026\n---------------------------------------\n- Portfolio page displays only project/company names and photo counts. Clicking a company name opens its full-screen photo gallery.\n- Gaurav Rubber Udyog shows its four supplied original angles; Rajdhani shows its own supplied photo.\n- The old Additional Exhibition Project entry was removed because its only image was the same Gaurav Rubber photograph. Add a different project from Django Admin after uploading that client's genuine photos.\n- Homepage no longer uses the duplicate Gaurav photo as an additional project preview.\n- Hero stall visual uses contain-fit sizing so the complete 3D stall image is visible without cropping.\n- Header and footer logo sizing is adjusted to keep the full EXOVENT logo visible.\n