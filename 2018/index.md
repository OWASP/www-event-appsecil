---
title: "Overview"
---

## Welcome to OWASP's {{ site.data.year-2018.config.title }}!

---

**{{ site.data.year-2018.config.title }} will take place on {{ site.data.year-2018.config.dates }} at Tel Aviv University, in central Tel Aviv.**

The annual OWASP AppSec Israel Conference is the largest conference in Israel for application security,<br>
and regularly draws hundreds of participants. [Over 650 people attended last year]({{ '/2017/' | relative_url }})!

But AppSecIL is not just for security experts!

Over 700 developers, testers, architects, product designers, and managers will attend this year.<br>
Everyone involved with the software lifecycle is welcome, regardless of type of software, website, mobile app, or any other type of application.

If you are responsible for, or involved with:
  - web security
  - devops security
  - cloud security
  - mobile security
  - application security
  - software development
  - quality assurance
  - software maintenance or operations

  ... you should join us at AppSecIL!

{{ site.data.year-2018.config.title }} will have THREE lecture tracks from an amazing group of speakers, some hands-on workshops, and additional activities such as a Capture the Flag competition.<br>
We also host a sponsors pavilion with vendor booths to promote the latest advances in security technology relevant to application security and developers.

{% if site.data.year-2018.keynotes %}
<br />

## Keynote Speakers

  {% for keynote in site.data.year-2018.keynotes %}
<img src="{{ keynote.image | prepend: '/assets/conferences/2018/img/' | relative_url | uri_escape }}" alt="{{ keynote.name }}" style="width:320px">
### {{ keynote.name }}
#### <em style="font-style: italic;">{{ keynote.company }}</em>
{% if keynote.url %}
#### <a href="{{ keynote.url }}" target="_blank">{{ keynote.title }}</a>
{% else %}
#### <strong style="font-size:large; font-weight:300; text-decoration:underline;">{{ keynote.title }}</strong>
{% endif %}

<br />

  {% endfor %}

{% endif %}

**Attendance is free, but [registration is required]({{ '/2018/register/' | relative_url }})!**

Don't forget to use the [#AppSecIL hashtag](https://twitter.com/hashtag/AppSecIL) on social media!

Please note that AppSecIL is family friendly! If you need to bring your baby with you in order to attend, please do so! We only request that you be sensitive to others close to you, if your child needs to make noise.<br>
Unfortunately we were not able to offer on-site childcare this year.

Note: The auditorium and other classrooms are wheelchair accessible. Please notify a staff member if there are any problems

---

### Hosted by:

<a href="https://owasp.org">
  <img src="{{ '/assets/conferences/2018/img/owasp_logo.jpg' | relative_url }}" alt="owasp logo" style="width:20em; margin-left:-0.75em;">
</a>

The Open Web Application Security Project (OWASP) is an open-source, not-for-profit application security organization made up of corporations, educational organizations, and individuals from around the world.
Providing free, vendor-neutral, practical, cost-effective application security guidance, the OWASP Foundation is the de-facto standards body for web application security used by developers and organizations globally.<br>
[Learn more about OWASP and membership benefits](https://www.owasp.org/index.php/Membership).
