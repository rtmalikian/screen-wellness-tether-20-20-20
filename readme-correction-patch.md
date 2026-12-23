# Tether README correction patch (prepared, NOT applied)

Prepared 9 December 2026 by the author, against the Tether README as at
commit `bfcb363` (7 October 2026), SHA-256
`d1bc33a10f2a4a57b69eb87447eaea38f1595733aa568943272dbef1fb44849a`.

This patch is prepared with the Week 9 paper and AWAITS THE AUTHOR'S
APPLICATION before submission. It was NOT pushed to the repository:
a direct commit to the author's own repo is outside the standing
authorisations for this run, and the correction changes the product's
public marketing copy. The manuscript states the correction is prepared
and pending application.

## 1. Repository description (GitHub repo description, not the README file)

Current: "Tether — macOS menu bar app for healthy screen breaks: 20-20-20
eye strain relief reminders, Pomodoro focus timer, hourly movement breaks
& buddy accountability. Reduce eye strain, sedentary fatigue & burnout
with science-backed break reminders. SwiftUI, private by design."

Change to: "Tether — macOS menu bar app for healthy screen breaks:
20-20-20 eye strain relief reminders, Pomodoro focus timer, movement
breaks every 30 minutes & buddy accountability. Short breaks can make
your eyes feel less tired while you keep taking them. SwiftUI, private
by design."

Reasons: (a) "hourly movement breaks" contradicts the README, which says
movement breaks come every 30 minutes; (b) "Reduce eye strain" is a
health claim no trial supports (see the Week 9 paper, §3.3 and §4);
the replacement states what the evidence does support.

## 2. Kowalsky trial (README "The Science Behind Tether", movement section)

Current line: "randomized crossover: hourly resistance-exercise breaks
significantly reduced mental fatigue at hour 4 (d=0.37)"

Change to: "randomized crossover (n=14): overall outcomes did not differ
significantly between conditions (p > 0.05); a post-hoc analysis of
single time points found lower mental fatigue at hour 4 (d = 0.37,
Bonferroni-adjusted p = 0.005). A post-hoc time-point result is
hypothesis-generating, not confirmatory."

Reason: the current line reports only the post-hoc hour-4 result, without
the overall null (Kowalsky et al. 2021, Workplace Health Saf
69(8):359-365).

## 3. Privacy section ("Is my data sent anywhere?" and "Privacy" badge)

Current: "The app makes zero network calls in v1 (buddy discovery uses
your local network only)."

Change to: "The app makes no calls to a remote server in v1. Buddy
discovery uses your local Wi-Fi network only."

Reason: local Wi-Fi buddy discovery IS network activity, so "zero network
calls" contradicts the parenthetical in the same sentence. The planned
Sparkle auto-updates (issue #8) will add update checks, which should be
disclosed when they ship.

## 4. Items checked and NOT changed

- Krukowski effect: the README already cites the corrected d = 0.29
  (February 2024 correction). No change needed. The earlier draft of the
  Week 9 paper wrongly claimed the README cited the uncorrected 0.73;
  that error is corrected in the paper, not in the README.
- Gale meta-analysis: the README says "meta-analysis of 53 acute RCTs".
  53 studies met eligibility and 39 were pooled (Gale et al. 2026, Obes
  Rev 27(11):e70152). The README wording is loose but not wrong in the
  same way; the paper uses the full-text numbers. No README change
  proposed here; flag for the author to consider.
- Ogut scoping review: the README says "moderate-to-low certainty
  overall". The full text states the overall certainty of the evidence
  was moderate to low (Ogut 2025, BMC Med Educ 25:1440), so the README
  summary is supported. No change needed. (Correction, Gate 6: the
  paper's earlier draft wrongly claimed the full text did not support
  this summary.)
