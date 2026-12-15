from django.core import mail
from django.test import TestCase, override_settings
from django.urls import reverse
from mainapp.models import Enquiry, Project

@override_settings(EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend', EXOVENT_ENQUIRY_EMAIL='info@exoventdesign.in')
class WebsiteFlowTests(TestCase):
    def test_home_and_portfolio_load(self):
        self.assertEqual(self.client.get(reverse('home')).status_code, 200)
        self.assertEqual(self.client.get(reverse('portfolio')).status_code, 200)
        gaurav = Project.objects.get(slug='gaurav-rubber-udyog')
        self.assertEqual(gaurav.photos.count(), 4)
        self.assertTrue(Project.objects.filter(slug='rajdhani').exists())
        self.assertFalse(Project.objects.filter(slug='additional-exhibition-project').exists())

    def test_enquiry_is_saved_and_email_sent(self):
        response = self.client.post(reverse('contact'), {
            'name': 'Test Visitor', 'company': 'Test Co', 'email': 'visitor@example.com',
            'phone': '+919999999999', 'event_name': 'Expo', 'stall_size': '6m x 3m',
            'message': 'Need an exhibition stall.',
        })
        self.assertRedirects(response, reverse('enquiry_success'))
        self.assertEqual(Enquiry.objects.count(), 1)
        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(self.client.get(reverse('enquiry_success')).status_code, 200)
