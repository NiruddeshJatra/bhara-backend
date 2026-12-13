from django.test import SimpleTestCase, override_settings

from services.otp import _generate_otp


class DemoOtpTest(SimpleTestCase):

  @override_settings(DEBUG=False, DEMO_FIXED_OTP=True, OTP_DEBUG_VALUE='111111')
  def test_demo_hosting_uses_the_fixed_code(self):
    self.assertEqual(_generate_otp(), '111111')

  @override_settings(DEBUG=False, DEMO_FIXED_OTP=False, OTP_DEBUG_VALUE='111111')
  def test_production_codes_are_random(self):
    codes = {_generate_otp() for _ in range(20)}
    self.assertGreater(len(codes), 1)
    self.assertTrue(all(len(code) == 6 and code.isdigit() for code in codes))
