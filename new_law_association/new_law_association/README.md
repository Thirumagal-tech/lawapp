# New Law Association – Django website

## Run it
```bash
python -m venv venv && source venv/bin/activate     # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations core
python manage.py migrate
python manage.py seed_demo          # demo lawyers, areas, testimonials, placeholder photos
python manage.py createsuperuser
python manage.py runserver
```
Site: http://127.0.0.1:8000/  ·  Admin: http://127.0.0.1:8000/admin/

## Replace with the real content
Admin → Lawyers → open a lawyer → upload the real photo and edit bio, education, cases, contact.
Firm address/phone/email: `FIRM` dict at the bottom of `lawsite/settings.py`.

## Features
- Home page with the two senior lawyers as clickable portraits
- Lawyer profile page (bio, education, notable matters, languages, bar enrollment, contact)
- Practice areas, About page, client testimonials
- Consultation booking form (validates date, closed Sundays, pre-selects lawyer) – requests appear in admin
- Admin for lawyers, practice areas, testimonials, appointments (mark as handled)
- Responsive, dark-mode aware, keyboard-focus friendly

## Before going live
Set `DEBUG=False`, a real `SECRET_KEY`, `ALLOWED_HOSTS`, and serve media files via your web server.
