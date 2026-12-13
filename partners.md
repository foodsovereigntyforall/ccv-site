---
title: Partners
permalink: /about/
---

<ul class="partners" role="list">
  {%- for partner in site.data.partners %}
  <li>
    <a class="partner" href="{{ partner.url }}" target="_blank" rel="noopener">
      <img src="{{ partner.logo | relative_url }}" alt="{{ partner.name }}" loading="lazy">
    </a>
    <p class="partner__blurb">{{ partner.blurb }}</p>
  </li>
  {%- endfor %}
</ul>
