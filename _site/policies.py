# Refund and Cancellation policy pages. Executed by _site/build.py (uses page, write, BLOG_CSS, EMAIL, PHONE, WA_ATTR, wa_btn).
# Edit the text here, then run: python3 _site/build.py

POLICY_UPDATED = "25 November 2026"

REFUND_BODY = f"""
<p>This Refund Policy explains when payments made to <strong>XRover Tech</strong> for our software products and services are refunded. It applies to XRover CRM, XRover 5, AdClearX, the TradingView → MT5 Connector, product demos and custom software development.</p>

<h2>1. Software subscriptions</h2>
<p>Our software is delivered digitally. Access is activated soon after payment, so subscription fees are <strong>non-refundable once access has been activated</strong>, except in the cases listed in section 4.</p>
<ul>
<li>Fees are not refunded for unused time in a billing period, for not using the software, or for a change of mind after activation.</li>
<li>Our software provides tools, automation and analysis. Refunds are not given on the basis of business, trading or other results you obtain while using it.</li>
<li>If you cancel, your access continues until the end of the period you have paid for. See our <a href="/cancellation-policy/">Cancellation Policy</a>.</li>
</ul>

<h2>2. Paid product demos</h2>
<p>A paid demo fee is non-refundable once the demo has taken place. If we cancel a demo and cannot offer you a new time that suits you, we refund the demo fee in full.</p>

<h2>3. Custom software development</h2>
<ul>
<li>Advance and milestone payments cover work that is planned, started or delivered.</li>
<li>Payments for work that has been delivered or approved are not refundable.</li>
<li>If a project is cancelled before work on a paid milestone has started, the payment for that milestone is refunded, minus any third-party costs already paid on your behalf (for example hosting, domains, licences or API fees).</li>
<li>Any other terms in a written quotation or agreement for your project take priority over this section.</li>
</ul>

<h2>4. When you are entitled to a refund</h2>
<ul>
<li><strong>Duplicate payment:</strong> if you were charged twice for the same order, the extra payment is refunded in full.</li>
<li><strong>Access not delivered:</strong> if we do not activate your access within 3 working days of a successful payment, and you have provided the details we need, you can choose a full refund.</li>
<li><strong>Cancelled before activation:</strong> if you cancel before your access has been activated, the payment is refunded in full.</li>
<li><strong>Extended service failure:</strong> if a fault on our side makes the software unusable for more than 3 consecutive days and we cannot fix it, we will either extend your subscription by the affected period or refund the unused part of the period, at your choice.</li>
</ul>

<h2>5. How to request a refund</h2>
<p>Contact us within <strong>7 days</strong> of the payment with your name, registered phone number or email, the product, and the payment or transaction ID:</p>
<ul>
<li>WhatsApp: <a {WA_ATTR} data-topic="a refund request">{PHONE}</a></li>
<li>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></li>
</ul>
<p>We reply within 2 working days and tell you whether the refund is approved.</p>

<h2>6. How refunds are paid</h2>
<p>Approved refunds are paid to the <strong>original payment method</strong> (card, UPI, net banking or wallet) within <strong>5–7 working days</strong> of approval. Your bank or payment provider may take a few extra days to show the amount in your account. We do not refund in cash or to a different account.</p>

<h2>7. Changes to this policy</h2>
<p>We may update this policy from time to time. The version on this page, with the date below, applies to payments made after that date.</p>
"""

CANCEL_BODY = f"""
<p>This Cancellation Policy explains how to cancel a subscription, a demo booking or a project with <strong>XRover Tech</strong>, and what happens when you do. Refunds are covered by our <a href="/refund-policy/">Refund Policy</a>.</p>

<h2>1. Cancelling a software subscription</h2>
<ul>
<li>You can cancel any subscription at any time by messaging us on WhatsApp or by email (details below).</li>
<li>Cancellation takes effect at the <strong>end of your current paid period</strong>. You keep full access until then, and you will not be charged again.</li>
<li>If your plan renews automatically, cancel at least <strong>24 hours before</strong> the renewal date to avoid the next charge. If you pay manually for each period, you can simply choose not to renew.</li>
<li>If you cancel <strong>before your access has been activated</strong>, your payment is refunded in full.</li>
<li>Once a subscription ends, access to the software stops. For XRover CRM, ask us before the end date if you want an export of your data.</li>
</ul>

<h2>2. Cancelling or rescheduling a product demo</h2>
<ul>
<li>You can reschedule a booked demo free of charge by telling us at least <strong>12 hours before</strong> the start time.</li>
<li>If you miss a demo without notice, it counts as delivered.</li>
<li>If we have to cancel a demo, we offer a new time or a full refund of any demo fee.</li>
</ul>

<h2>3. Cancelling a custom development project</h2>
<ul>
<li>Either side can cancel a project by giving written notice by email or WhatsApp.</li>
<li>Work completed up to the cancellation date is payable, and we hand over the work that has been paid for.</li>
<li>Refunds of advance payments follow section 3 of our <a href="/refund-policy/">Refund Policy</a>.</li>
</ul>

<h2>4. Cancellation by XRover Tech</h2>
<p>We may suspend or cancel access, without refund, if an account is used in breach of our terms. This includes sharing or reselling access, attempting to copy or reverse-engineer the software, or using it for unlawful purposes. If we decide to discontinue a product, we give advance notice and refund the unused part of any paid period.</p>

<h2>5. How to cancel</h2>
<p>Send your name, registered phone number or email, and the product you want to cancel:</p>
<ul>
<li>WhatsApp: <a {WA_ATTR} data-topic="cancelling my subscription">{PHONE}</a></li>
<li>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></li>
</ul>
<p>We confirm every cancellation in writing within 2 working days.</p>
"""

def _policy(path, title, h1, desc, body):
    html_body = f"""  <div class="wrap page-head">
    <span class="eyebrow">Policies</span>
    <h1 style="font-size:clamp(2rem,4.6vw,3.2rem)">{h1}</h1>
    <p class="lead">Last updated: {POLICY_UPDATED}</p>
  </div>
  <section class="band" style="padding-top:20px">
    <div class="wrap">
      <article class="article">
{body.strip()}
      <h2>Contact</h2>
      <p>XRover Tech, Kannur, Kerala, India · <a href="mailto:{EMAIL}">{EMAIL}</a> · WhatsApp {PHONE}</p>
      </article>
    </div>
  </section>"""
    write(path.strip("/") + "/index.html", page(path, title, desc, html_body, head_extra=BLOG_CSS))

_policy("/refund-policy/", "Refund Policy | XRover Tech", "Refund Policy",
        "Refund Policy of XRover Tech for software subscriptions, product demos and custom software development, including how and when refunds are paid.",
        REFUND_BODY)
_policy("/cancellation-policy/", "Cancellation Policy | XRover Tech", "Cancellation Policy",
        "How to cancel an XRover Tech software subscription, product demo or custom development project, and what happens when you cancel.",
        CANCEL_BODY)
