"""Creates demo content: two senior lawyers with placeholder photos, practice areas, testimonials.
Replace the photos and text from /admin/ with the real ones."""
from django.conf import settings
from django.core.management.base import BaseCommand
from PIL import Image, ImageDraw, ImageFont

from core.models import Lawyer, PracticeArea, Testimonial


def placeholder(path, initials, colour):
    img = Image.new("RGB", (800, 1000), colour)
    d = ImageDraw.Draw(img)
    font = None
    for name in ("DejaVuSerif.ttf", "georgia.ttf", "times.ttf", "arial.ttf"):
        try:
            font = ImageFont.truetype(name, 260)
            break
        except OSError:
            continue
    if font is None:
        font = ImageFont.load_default(size=260)
    w = d.textlength(initials, font=font)
    d.text(((800 - w) / 2, 340), initials, fill=(240, 232, 214), font=font)
    img.save(path, quality=90)


class Command(BaseCommand):
    help = "Load demo data"

    def handle(self, *args, **opts):
        folder = settings.MEDIA_ROOT / "lawyers"
        folder.mkdir(parents=True, exist_ok=True)
        data = [
            dict(name="Adv. R. Venkatesan", designation="Founding Senior Partner",
                 specialization="Civil & Property Litigation", experience_years=32,
                 bar_enrollment="MS/1234/1993", languages="Tamil, English, Hindi",
                 short_bio="Three decades of appearances before the Madras High Court.",
                 bio="Adv. Venkatesan founded New Law Association after a decade at the Madras High Court. "
                     "He handles complex civil disputes, title and partition suits, and commercial recoveries.\n\n"
                     "Clients value his careful preparation and his habit of explaining every step of a case in plain language.",
                 education="B.A., Presidency College, Chennai\nLL.B., Government Law College, Chennai\nLL.M. (Property Law), University of Madras",
                 notable_cases="Landmark partition suit involving ancestral temple lands\nMulti-party commercial recovery for a textile exporter\nLong-running tenancy dispute decided at the High Court",
                 email="venkatesan@newlawassociation.example", phone="+91 44 0000 0001", order=1, colour=(29, 42, 74)),
            dict(name="Adv. S. Meenakshi", designation="Senior Partner",
                 specialization="Family, Criminal & Women's Rights Law", experience_years=26,
                 bar_enrollment="MS/2210/1999", languages="Tamil, English, Telugu",
                 short_bio="A trusted voice in family and criminal matters, known for calm advocacy.",
                 bio="Adv. Meenakshi leads the firm's family and criminal practice. She represents clients in divorce, custody, "
                     "domestic-violence and bail matters, with sensitivity and firm advocacy.\n\n"
                     "She also volunteers with legal-aid camps across Tamil Nadu.",
                 education="B.Sc., Stella Maris College, Chennai\nLL.B., Dr. Ambedkar Government Law College\nDiploma in Criminal Law",
                 notable_cases="Landmark custody ruling on relocation of minor children\nSuccessful anticipatory bail in a high-profile financial case\nMaintenance order enforced across states",
                 email="meenakshi@newlawassociation.example", phone="+91 44 0000 0002", order=2, colour=(110, 52, 64)),
        ]
        for item in data:
            colour = item.pop("colour")
            initials = "".join(w[0] for w in item["name"].replace("Adv. ", "").split()[:2])
            fname = f"{initials.lower()}_placeholder.jpg"
            placeholder(folder / fname, initials, colour)
            Lawyer.objects.update_or_create(name=item["name"], defaults={**item, "photo": f"lawyers/{fname}"})

        areas = [
            ("Civil & Property Law", "Title verification, partition, tenancy, injunctions and recovery suits."),
            ("Family Law", "Divorce, custody, maintenance, adoption and domestic-violence protection."),
            ("Criminal Defence", "Bail, anticipatory bail, trials and appeals in all courts."),
            ("Corporate & Commercial", "Contracts, company incorporation, compliance and dispute resolution."),
            ("Labour & Employment", "Termination disputes, industrial matters and employment contracts."),
            ("Wills & Succession", "Drafting wills, probate, legal-heir certificates and estate disputes."),
        ]
        for i, (t, d) in enumerate(areas):
            PracticeArea.objects.update_or_create(title=t, defaults={"description": d, "order": i})

        for n, m, t in [
            ("K. Ramesh", "Property dispute", "They read every document and told me honestly what to expect. We got our land back."),
            ("Priya N.", "Family matter", "Calm, kind and always reachable. I never felt alone through a difficult year."),
            ("Mohamed A.", "Business contract", "Clear advice, fair fees and no surprises."),
        ]:
            Testimonial.objects.update_or_create(client_name=n, defaults={"matter": m, "text": t})
        self.stdout.write(self.style.SUCCESS("Demo data loaded."))
