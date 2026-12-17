---
title: "Team"
---

## The people behind the conference

OWASP's AppSec Israel is made by the people who contribute their time, brains, and patience to its success.<br>
The following people are working to ensure that OWASP AppSec Israel is a success.

If you feel that you also can contribute or have interesting ideas regarding the conference,<br>
please don't hesitate to contact [AviD](mailto:avi.douglen@owasp.org) directly.


### Contributors

AppSec Israel 2017 was organized by:

{% for member in site.data.year-2017.team.board %}
 - {{ member.name }} ({{ member.title }}) - *{{ member.role }}*
{% endfor %}

<br />

The amazing talks at AppSecIL were reviewed and selected by the Content Committee, formed from a group of leading security experts. The Committee includes:

{% for member in site.data.year-2017.team.content %}
 - {{ member.name }} ({{ member.title }})
{% endfor %}

<br />

We also had a lot of help from volunteers, including:

{% for member in site.data.year-2017.team.volunteers %}
 - {{ member.name }} ({{ member.title }}) - *{{ member.role }}*
{% endfor %}

In addition, logistics and operations were coordinated by Sarah Manning, from [Tikshoret.Biz](http://tikshoret.biz/).
