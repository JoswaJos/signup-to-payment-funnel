# signup-to-payment-funnel

Bottleneck: sign-up to paid conversion is 39.9%. The two biggest leaks are KYC (−251 users) and payment success (−99).
Evidence: Android UPI payments succeed only 64.3% of the time, against 84.5% for iOS UPI. Paid social users finish KYC at 60.6%, against 83.8% for organic.
Root cause: the same method works on iOS, so this is an Android UPI integration bug, not user intent. KYC drop is concentrated in low-intent ad traffic.
Fix proposed: Eng should audit the Android UPI intent/callback flow and add a one-tap "retry with card" fallback. Growth should test a simplified KYC for paid social and tighten ad targeting.
Success metric: Android UPI success rises from 64% to over 80%, and overall conversion goes from 39.9% to about 44%, measured over 2 weeks.
